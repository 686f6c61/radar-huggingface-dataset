# ScottBiggs2/llm-zoo-gpt2-small-b015-n100

## Resumen

`llm-zoo-gpt2-small-b015-n100` es un artefacto de investigación publicado por ScottBiggs2 (con la colaboración de Bedionita Soro, Saumya Gupta, Bruno Andreis y Sung Ju Hwang) que forma parte de un "zoo" de 100 modelos GPT-2 small. Todos los miembros comparten un tronco común y se ramifican entrenando cada uno sobre una mezcla distinta de cinco dominios de datos (web, código, matemáticas, libros y multilingüe). El objetivo no es ofrecer un modelo de propósito general, sino estudiar la estructura del espacio de pesos en una población de modelos que difieren únicamente en su distribución de entrenamiento.

Cada miembro tiene 124.439.808 parámetros con la arquitectura estándar de GPT-2 small (12 capas, dimensión oculta 768, 12 cabezas de atención) y un vocabulario BPE de 50.257 tokens. El modelo se entrena desde cero con un presupuesto fijo de 20 tokens por parámetro y sin ajuste por instrucciones ni alineamiento de seguridad. El checkpoint concreto `b015-n100` corresponde a una rama con fracción beta de 0,15 y a una población de 100 miembros.

El interés técnico reside en que el repositorio acompaña al paper "A Night at the LLM Zoo: Data Conditioned Flow Matching for Generating Pretrained LLM Weights" (arXiv:2611.07103), que propone generar pesos de modelos preentrenados condicionados por la mezcla de datos. Por tanto, este modelo debe tratarse como material de estudio sobre dinámica de pesos y no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 small), 12 capas, hidden size 768, 12 cabezas |
| Parametros totales | 124.439.808 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens (contexto estandar de GPT-2; no se indica otro en la model card) |
| Tipos de cuantizacion | no disponible (pesos en float32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el corpus multilingüe usa fineweb-2 en `fra_Latn`, pero no se declara soporte idiomático formal) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors` + `config.json` por miembro) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only idéntico a GPT-2 small: 12 capas, dimensión oculta 768, 12 cabezas de atención, dropout 0,0 y `lm_head` atado a la embedding de entrada, con vocabulario BPE de 50.257 tokens. El entrenamiento parte de un tronco compartido entrenado durante 16.140 pasos de optimizador con semilla 1234; después, cada miembro se ramifica y entrena una fracción beta = 0,15 del presupuesto restante (0,15 × 18.988 pasos) sobre su propia mezcla de datos. El presupuesto global es de 20 tokens por parámetro.

Los datos provienen de cinco corpus públicos: `HuggingFaceFW/fineweb-edu` (split `train`, muestra sample-10BT) para web, `codeparrot/codeparrot-clean` para código, `open-web-math/open-web-math` para matemáticas, `manu/project_gutenberg` (split `en`) para libros y `HuggingFaceFW/fineweb-2` (split `train`, `fra_Latn`) para multilingüe. Cada miembro tiene asociados sus pesos de mezcla `pi` sobre esos cinco dominios en `members.json`. No se menciona RLHF, DPO ni ajuste por instrucciones. Los pesos se convierten desde los vectores planos originales a float32 de forma verificada bit-exacta para cada miembro.

## Capacidades

- Generación de texto autoregresiva básica, limitada por el tamaño del modelo y el presupuesto de entrenamiento.
- Modelado de lenguaje condicionado por dominio: cada miembro refleja la mezcla de datos con la que fue entrenado, lo que permite estudiar efectos de composición de datos.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agente.
- No tiene modo thinking ni capacidades de visión o audio.
- Capacidades multilingües limitadas y no documentadas formalmente; solo hay evidencia indirecta por la presencia de fineweb-2 en francés en el corpus.
- Sirve como punto de partida para experimentos de interpolación y análisis de espacio de pesos.

## Casos de uso

- Investigación sobre espacio de pesos: comparar los 100 miembros para estudiar cómo la mezcla de datos desplaza los pesos en un mismo tronco compartido.
- Reproducción de experimentos del paper: usar los checkpoints y `members.json` para validar los resultados de flow matching condicionado por datos.
- Estudio de composición de datasets: analizar la relación entre los pesos `pi` de cada miembro y su comportamiento en dominios concretos (código, matemáticas, etc.).
- Benchmark de métodos de merging: emplear los miembros como población controlada para evaluar técnicas de interpolación o model soup.
- Docencia e ilustración de dinámica de entrenamiento: mostrar cómo un mismo tronco da lugar a modelos con distribuciones distintas sin cambiar la arquitectura.
- Generación de texto de baja exigencia en entornos de prueba: usar el modelo como baseline débil en pipelines de evaluación o tests de integración con transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 500 MB para los pesos (124,4 M de parámetros × 4 bytes), más memoria para activaciones y KV cache.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) e incluso en CPU.
- GPU recomendadas: no se requiere hardware de datacenter; una RTX 4090 o A100 no aportan ventaja significativa por el tamaño del modelo.
- Opciones de despliegue: `transformers` con `GPT2LMHeadModel` (carga por subcarpeta `members/member_XXX`), y potencialmente llama.cpp/Ollama/vLLM si se convierte a GGUF, aunque no se documenta esa conversión.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, la inferencia sería de baja latencia en GPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| `ScottBiggs2/llm-zoo-gpt2-small-b015-n100` | 124,4 M | 1024 | Apache-2.0 | Artefacto de investigación (zoo de pesos) |
| GPT-2 small (OpenAI) | 124 M | 1024 | MIT | Modelo de propósito general preentrenado |
| GPT-2 medium (OpenAI) | 355 M | 1024 | MIT | Modelo de propósito general preentrenado |
| DistilGPT-2 | 82 M | 1024 | Apache-2.0 | Modelo destilado para generación ligera |

La comparación con GPT-2 small es la más directa por arquitectura y número de parámetros, pero la diferencia clave es el propósito: el zoo está pensado para estudiar el espacio de pesos, no para uso general. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Calidad de texto débil: entrenado desde cero con presupuesto fijo y corpus pequeños, según advierte la propia model card.
- Sin ajuste por instrucciones ni alineamiento de seguridad; no debe usarse en aplicaciones de cara al usuario sin supervisión.
- Riesgo elevado de alucinación y de generar contenido incoherente o sesgado.
- Contexto limitado a 1024 tokens, insuficiente para tareas de contexto largo.
- Idiomas soportados no documentados; el multilingüismo se limita a la presencia de francés en el corpus.
- Los datos de entrenamiento conservan sus propias licencias y términos; deben revisarse las dataset cards antes de reutilizarlos.
- Aunque los pesos son Apache-2.0, el uso comercial no está pensado ni validado para este artefacto.
- No apto para producción: es material de investigación y así debe tratarse.

## Enlaces

- Hugging Face: https://huggingface.co/ScottBiggs2/llm-zoo-gpt2-small-b015-n100
- Paper: https://arxiv.org/abs/2611.07103
- Código: https://github.com/ScottBiggs2/A-Night-at-the-LLM-Zoo
- Colección GPT-2 Zoo: https://huggingface.co/collections/ScottBiggs2/gpt-2-zoo-6add2361acc7c9c710b8dbb6
- Dataset web: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset código: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Dataset matemáticas: https://huggingface.co/datasets/open-web-math/open-web-math
- Dataset libros: https://huggingface.co/datasets/manu/project_gutenberg
- Dataset multilingüe: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
