# sparticle62/pssa

## Resumen

PSSA (plastic state space architecture) es un modelo de secuencia recurrente desarrollado por el usuario sparticle62, implementado desde cero en Rust sin PyTorch ni ningún framework de autograd: el forward pass, el backward pass y el optimizador están escritos a mano, y cada ruta optimizada (batched o GPU) se valida contra una implementación escalar de referencia en CPU. El modelo sustituye la atención por un escaneo de espacio de estados afín como mezclador de secuencias, complementado con un banco de memoria plástica con recuperación ordenada y slots protegidos, y una compuerta refractaria que suprime escrituras repetidas.

La relevancia del proyecto es doble. Por un lado, demuestra empíricamente que una arquitectura SSM recurrente puede superar a un transformer con el mismo número de parámetros en perplejidad sobre WikiText-103 (54,44 frente a 83,81) y ser aproximadamente 12 veces más rápida generando en CPU (226 ms frente a 2735 ms para 200 tokens). Por otro, el repositorio principal publica únicamente código de investigación y checkpoints en bruto; los pesos empaquetados y utilizables viven en ports externos del usuario NSC64.

El modelo no debe confundirse con un LLM listo para producción: se trata de un experimento de arquitectura a escala de 105-109M de parámetros, entrenado sobre corpus limitados (WikiText-103 limpio, TinyStories, FineWeb-Edu, OpenWebMath y CodeParrot) y sin datos publicados de benchmarks estándar como MMLU o HumanEval.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SSM recurrente (escaneo afín) sin atención, con banco de memoria plástica y compuerta refractaria |
| Parámetros totales | 109M (port PyTorch `pssa-100m`) / 107M (destilado `pssa-distill-105m`) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (pesos publicados del port); no se documentan cuantizaciones GGUF/INT8 |
| Idiomas soportados | no disponible (entrenamiento mayoritario en inglés: WikiText-103, TinyStories, FineWeb-Edu) |
| Licencia | Apache-2.0 (modelo base); GPL-3.0 para `pssa-distill-105m` |
| Formato de pesos | `.pssa` (checkpoints nativos) y safetensors bf16 en el port PyTorch |

## Arquitectura y entrenamiento

PSSA es un modelo de secuencia recurrente puro: el mezclador temporal es un escaneo de espacio de estados afín, sin mecanismo de atención. Sobre esa base se añaden dos componentes propios: un banco de memoria plástica con recuperación ordenada y slots protegidos, que permite almacenar y recuperar información de forma selectiva, y una compuerta refractaria que penaliza escrituras repetidas en memoria, análoga al periodo refractario neuronal. La implementación original está en Rust con rutas batched y CUDA, y cada una se contrasta contra un gemelo escalar en CPU con una diferencia máxima de gradiente de 2,98e-8.

El entrenamiento se realizó sobre WikiText-103 limpio, con el mismo corpus, presupuesto de tokens y schedule que un transformer baseline con parámetros emparejados, y se evaluó sobre una porción retenida de 198.939 tokens no vistos. El port PyTorch de 109M se entrenó desde cero con 4B tokens de TinyStories y FineWeb-Edu, con tokenizador BPE byte-level de 16k. La variante destilada de 107M partió del checkpoint base `ck256.pssa` y se entrenó durante 5.000 actualizaciones sobre unos 2 GB de FineWeb-Edu, OpenWebMath y CodeParrot, destilando de Qwen3-8B con una pérdida combinada de 0,5 CE + 0,5 KL a temperatura 2,0. No se documenta uso de RLHF ni DPO.

## Capacidades

- Modelado de lenguaje autoregresivo a nivel de token y predicción de siguiente token.
- Generación de texto coherente a corto plazo, condicionada al corpus de entrenamiento (cuentos simples, texto web educativo).
- Razonamiento matemático y de código incipiente en la variante destilada, por la inclusión de OpenWebMath y CodeParrot en su mezcla de entrenamiento.
- Inferencia eficiente en CPU gracias a la naturaleza recurrente del escaneo, sin coste cuadrático de atención.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe explícita.
- No se documenta modo thinking, visión ni audio.
- El port incluye kernel Triton fusionado para CUDA y escaneo plano para CPU.

## Casos de uso

- Investigación en arquitecturas SSM: PSSA sirve como banco de pruebas reproducible para comparar mezcladores recurrentes frente a atención con presupuesto de parámetros y tokens controlado, gracias al harness de evaluación y a los scripts de reproducción del repositorio.
- Generación de texto en dispositivos con CPU únicamente: con 109M de parámetros y 226 ms para 200 tokens en CPU, es viable para prototipos de autocompletado o generación de texto corto en entornos sin GPU.
- Destilación de modelos grandes a arquitecturas eficientes: el pipeline de `pssa-distill-105m` (CE + KL contra Qwen3-8B) es un ejemplo práctico de destilación hacia un estudiante recurrente de ~107M.
- Educación y divulgación: la implementación manual de forward, backward y optimizador en Rust, con gemelo de referencia en CPU, es material didáctico para entender el entrenamiento de SSM sin autograd.
- Experimentos de memoria plástica: el banco de memoria con slots protegidos y compuerta refractaria permite estudiar recuperación selectiva de información en secuencias largas.
- Validación de kernels: el contraste sistemático entre rutas optimizadas y referencia escalar (diferencia de gradiente 2,98e-8) sirve como metodología para verificar implementaciones CUDA/Triton personalizadas.
- Prototipado de modelos pequeños en inglés para tareas de lenguaje acotadas (generación de cuentos, continuación de texto educativo) con la variante `pssa-100m`.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre una porción retenida de 198.939 tokens de WikiText-103 limpio, con baseline transformer de parámetros emparejados:

| Modelo | Cross entropy | Perplejidad | Precisión siguiente token |
|---|---|---|---|
| PSSA | 3,9971 | 54,44 | 24,08% |
| Transformer baseline | 4,4285 | 83,81 | 18,02% |

Métricas de eficiencia declaradas:

| Métrica | PSSA | Transformer baseline |
|---|---|---|
| Generación de 200 tokens en CPU | 226 ms | 2735 ms (~12x más lento) |
| Throughput de entrenamiento en GPU (ruta CUDA) | ~900 tokens/s | no disponible |
| Throughput de entrenamiento en CPU | ~210 tokens/s | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,22 GB en bf16 para 109M de parámetros; menos de 0,5 GB incluyendo overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU con soporte CUDA para la ruta Triton fusionada; una RTX 3060 o superior es más que suficiente. Para entrenamiento, una única GPU consumer moderna basta para el presupuesto de 4B tokens a ~900 tokens/s.
- Cabe holgadamente en GPU consumer: RTX 4090, RTX 3090, RTX 3060, e incluso en iGPU con suficiente memoria compartida.
- Despliegue: el port `pssa-100m` incluye un loader autocontenido (escaneo plano en CPU, kernel Triton fusionado en CUDA). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 226 ms para 200 tokens en CPU según la model card; el throughput en GPU no se detalla para inferencia.
- Almacenamiento: pesos bf16 de ~218 MB para el port de 109M.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad WikiText-103 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PSSA (este modelo) | 109M / 107M | no disponible | 54,44 | Apache-2.0 / GPL-3.0 (destilado) | Pesos en HF vía ports de NSC64 |
| Transformer baseline (emparejado) | ~109M | no disponible | 83,81 | no aplica | Solo como referencia en la model card |
| Mamba (referencia SSM) | 130M–2,8B | hasta 2k-32k según variante | no comparable directamente | Apache-2.0 | Pesos públicos en HF |
| Qwen3-8B (profesor de destilación) | 8B | 32k+ | no disponible en esta ficha | Apache-2.0 | Pesos públicos en HF |

La comparación con Mamba es cualitativa: ambos son SSM sin atención, pero PSSA añade memoria plástica y compuerta refractaria, y no se han publicado evaluaciones cruzadas entre ambos en la información disponible.

## Limitaciones y advertencias

- Es código de investigación en desarrollo activo, no un modelo listo para producción; el autor lo etiqueta explícitamente como tal.
- El repositorio principal (`sparticle62/pssa`) no contiene pesos empaquetados: los checkpoints son archivos `.pssa` en bruto o ports de terceros (NSC64), lo que añade dependencia de mantenimiento externo.
- Entrenado principalmente en inglés (WikiText-103, TinyStories, FineWeb-Edu); no hay evidencia de competencia multilingüe.
- Riesgo alto de alucinación y deriva en generaciones largas: a 109M de parámetros y con 24,08% de precisión de siguiente token, la coherencia es limitada.
- No se documenta longitud de contexto soportada, lo que impide planificar su uso en tareas de contexto largo.
- La variante destilada `pssa-distill-105m` está bajo GPL-3.0, lo que restringe su uso comercial; solo el modelo base y el port `pssa-100m` son Apache-2.0.
- Sin benchmarks estándar publicados (MMLU, HumanEval, GSM8K), la evaluación comparativa con LLM convencionales no es posible con los datos disponibles.
- Sesgos conocidos: no documentados, pero heredables de WikiText-103 y FineWeb-Edu (sesgo de dominio enciclopédico y web en inglés).
- La ruta CUDA depende de un kernel Triton específico; no hay soporte documentado para frameworks de serving estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sparticle62/pssa
- Repositorio de código y scripts de reproducción: https://github.com/Sparticle62ops/pssa
- Port PyTorch 109M: https://huggingface.co/NSC64/pssa-100m
- Variante destilada 107M: https://huggingface.co/NSC64/pssa-distill-105m
- Checkpoints de entrenamiento en curso: https://huggingface.co/sparticle62/pssa-checkpoints-run2
- Miniatura del proyecto: https://huggingface.co/sparticle62/pssa/resolve/main/logo.png
