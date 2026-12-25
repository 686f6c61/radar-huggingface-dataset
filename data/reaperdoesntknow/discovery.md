# reaperdoesntknow/Discovery

## Resumen

DiscoverLM-70M-Base es un modelo de lenguaje causal de 70 millones de parámetros desarrollado por el usuario reaperdoesntknow y publicado en Hugging Face bajo el identificador `reaperdoesntknow/Discovery`. Su propuesta principal no es el tamaño, sino la arquitectura: sustituye la atención estándar por producto escalar (Q·Kᵀ) por una "Mixture-of-Attentions" (MoA) basada en distancias métricas de Mahalanobis, con la desigualdad triangular impuesta mediante un regularizador durante el entrenamiento.

El modelo está orientado a generación de texto en inglés y se ha afinado con SFT sobre tres datasets (razonamiento multi-paso, matemáticas e instrucciones generales). Con 70M de parámetros y un repositorio de 0,3 GB, es lo bastante pequeño para ejecutarse en hardware de consumo, lo que lo convierte en una pieza interesante para investigar arquitecturas alternativas al transformer clásico sin necesidad de clústeres GPU.

Su relevancia actual reside en que explora una línea de investigación poco habitual (atención geométrica con garantías métricas) y lo hace en un rango de tamaño donde cualquiera puede reproducir y auditar el diseño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Mixture-of-Attentions (MoA): 4 bloques MoA, atención métrica de Mahalanobis, enrutado top-2, HyperFFN y MoA LM Head |
| Parámetros totales | 70.569.408 (metadatos del Hub); 69,1M según la model card |
| Parámetros activos | No disponible (el enrutado top-2 es por token, pero no se publica el desglose de activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | cc (Creative Commons, sin variante especificada) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura se aparta del transformer convencional en varios puntos. En lugar de puntuar la atención con un producto escalar bilineal, cada una de las 64 cabezas opera en un espacio métrico de 8 dimensiones con escala diagonal aprendida, un origen de bola aprendido y un radio adaptativo que permite podar pares fuera de la bola antes del softmax. El regularizador de desigualdad triangular se aplica sobre tripletas aleatorias muestreadas durante el entrenamiento. Cada token enruta su atención entre cuatro caminos paralelos (convolución local depthwise, atención métrica global, mezcla de canales con puertas y atención métrica multi-query) mediante un router top-2 con puertas de características.

El resto del bloque incorpora BlackHoleRoPE (codificación posicional rotatoria con perturbaciones de fase aprendidas desde una base de Fourier compacta, con compuertas de energía para V acotadas en [0.5, 2.0]) y un HyperFFN de tres ramas (SwiGLU, convolución causal depthwise separable y cuello de botella de bajo rango con puertas), también con selección dispersa top-2 por token. La cabeza de proyección al vocabulario (48.000 entradas, tokenizador propio) ejecuta su propia mezcla de atenciones con 32 cabezas antes de proyectar a logits, con pesos atados al embedding de entrada.

El presupuesto de parámetros según el autor: embedding (24,6M, 35,5%), 4 bloques MoA (28,9M, 41,8%), HyperFFN compartido (4,2M, 6,1%), MoA LM Head (10,8M, 15,6%) y RoPE + normas (0,6M, 0,9%). El entrenamiento es SFT (etiqueta `trl`/`sft`) sobre `nohurry/Opus-4.6-Reasoning-3000x-filtered` (razonamiento multi-paso), `openbmb/UltraData-Math` (matemáticas) y `yahma/alpaca-cleaned` (seguimiento de instrucciones). No se documenta número de tokens, número de épocas, hiperparámetros ni si hubo RLHF o DPO. El tokenizador incluye tokens especiales para turnos de conversación y para marcas de razonamiento (etiquetas tipo think, además de tokens de cadena de razonamiento).

## Capacidades

- Generación de texto causal en inglés con vocabulario de 48.000 tokens.
- Seguimiento de instrucciones y formato conversacional mediante tokens especiales de sistema, usuario, asistente y razonamiento.
- Razonamiento multi-paso y resolución de problemas matemáticos, por los datasets de SFT empleados.
- Estructura explícita de cadena de razonamiento mediante tokens dedicados (marcadores de reasoning/think).
- Atención dispersa por poda de bola y enrutado top-2, que reduce el cómputo efectivo por token.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Investigación de arquitecturas de atención: el modelo sirve como banco de pruebas reproducible (0,3 GB de pesos) para comparar atención métrica frente a atención por producto escalar en tareas controladas.
- Experimentos académicos de bajo coste: al caber en una GPU de consumo, permite validar regularizadores geométricos (desigualdad triangular) sin infraestructura de clúster.
- Demostraciones educativas de razonamiento estructurado: los tokens de turno y de razonamiento permiten ilustrar cómo se separa la cadena interna del texto final en un modelo pequeño.
- Prototipado de pipelines de chat en inglés: con el formato de tokens especiales se puede integrar un bucle de conversación multi-turno en entornos de desarrollo antes de escalar a modelos mayores.
- Fine-tuning ligero en dominios acotados: 70M de parámetros hacen viable el ajuste completo o con LoRA en una única GPU para tareas de instrucciones específicas en inglés.
- Evaluación de cuantización y despliegue: permite medir degradación de calidad y latencia en hardware modesto antes de comprometerse con modelos de mayor tamaño.
- Pruebas de robustez de tokenizadores personalizados: el tokenizador propio de 48.000 entradas permite estudiar efectos de vocabulario en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no se publican cifras. Con 70M de parámetros en safetensors, la inferencia en fp32 ronda los 0,28 GB de pesos y en fp16/bf16 unos 0,14 GB, más la caché KV; el repositorio completo ocupa 0,3 GB.
- GPU recomendadas: no disponible en la documentación del autor. Por tamaño, cualquier GPU consumer reciente (RTX 3060, RTX 4090, etc.) es suficiente para inferencia, y también CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM; los pesos por sí solos son muy pequeños.
- Opciones de despliegue: la model card usa `transformers` con una clase personalizada (`MoA.MoAMetricLM`) importada del paquete `MoA`, no incluido en la información del Hub. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, ni existen conversiones GGUF publicadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos de referencia ni datos comparativos de rendimiento frente a otras arquitecturas del mismo rango (por ejemplo, transformers pequeños de 70M-125M). La model card solo compara conceptualmente su diseño con el transformer estándar (tabla de atención, codificación posicional, dispersión, FFN y cabeza LM), sin cifras.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evaluación multilingüe.
- Tamaño de 70M: capacidad de razonamiento limitada frente a modelos de miles de millones de parámetros, aunque los datasets de SFT incluyan razonamiento y matemáticas.
- Riesgo de alucinación esperable en un modelo de este tamaño y sin datos de evaluación publicados.
- No se documenta la longitud de contexto soportada, lo que impide planificar tareas que requieran ventanas largas.
- La licencia "cc" no especifica variante (BY, BY-SA, BY-NC, etc.); antes de uso comercial conviene verificar los términos exactos en el repositorio.
- Dependencia de código personalizado: la carga requiere el módulo `MoA` (`MoAMetricLM`, `MoAMetricConfig`), que no forma parte de `transformers` estándar y no está referenciado como paquete instalable en la información disponible.
- Discrepancia menor en el recuento de parámetros: los metadatos del Hub indican 70.569.408 y la model card 69,1M.
- Sin resultados de benchmarks ni evaluación de sesgos publicados; el modelo no debe usarse en producción sin evaluación previa.
- El identificador del repositorio (`reaperdoesntknow/Discovery`) y el nombre de la model card (`DiscoverLM-70M-Base`) no coinciden literalmente; conviene comprobar el nombre exacto al cargar el modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reaperdoesntknow/Discovery
- Dataset de razonamiento: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset de matemáticas: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset de instrucciones: https://huggingface.co/datasets/yahma/alpaca-cleaned
