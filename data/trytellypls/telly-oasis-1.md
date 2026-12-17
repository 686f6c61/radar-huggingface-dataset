# Trytellypls/telly-oasis-1

## Resumen

Telly Oasis 1 es un modelo de generacion de texto de tipo decoder-only con arquitectura GPT-2, entrenado desde cero en PyTorch por el autor Trytellypls. Se trata de un modelo de escala muy reducida, con 25.516.032 parametros, 8 capas, 8 cabezas de atencion y una dimension oculta de 512, disenado para generacion de texto en ingles a nivel de caracteres con un vocabulario de 98 simbolos.

El modelo se publica bajo licencia MIT y se distribuye en formato PyTorch (repo de 1,3 GB), lo que sugiere que los pesos pueden estar almacenados en precision completa o con estados de optimizador. Su relevancia es limitada en terminos de rendimiento frente a modelos modernos, pero resulta interesante como ejemplo de entrenamiento from-scratch y como base educativa para experimentar con arquitecturas transformer pequenas.

No se dispone de informacion sobre datos de entrenamiento, longitud de contexto, benchmarks ni procesos de alineacion (RLHF/DPO). La model card es minima y se limita a especificaciones arquitectonicas basicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 decoder-only transformer |
| Parametros totales | 25.516.032 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch; cuantizacion a FP16/BF16/INT8/INT4 no documentada) |
| Idiomas soportados | ingles (a nivel de caracteres, vocabulario de 98 simbolos) |
| Licencia | MIT |
| Formato de pesos | PyTorch (repo de 1,3 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura clasica de GPT-2: transformer decoder-only con 8 capas, 8 cabezas de atencion y dimension oculta de 512. La tokenizacion es a nivel de caracteres, con un vocabulario de 98 simbolos en ingles, lo que implica que el modelo genera texto caracter a caracter en lugar de usar un tokenizador BPE como el GPT-2 original.

El entrenamiento se realizo desde cero (from-scratch) en PyTorch, segun indica la model card. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de post-entrenamiento como RLHF, DPO o instruction tuning. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). El tamano del repositorio (1,3 GB) es desproporcionado para 25,5 millones de parametros en FP32 (que ocuparian aproximadamente 100 MB), lo que sugiere que el repo puede contener checkpoints intermedios, estados de optimizador u otros artefactos no documentados.

## Capacidades

- Generacion de texto en ingles a nivel de caracteres (vocabulario de 98 simbolos).
- Modelado autoregresivo basico: continuacion de texto y completado de secuencias.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles (vocabulario de caracteres ingleses).
- No se documentan capacidades especiales como vision, audio, thinking mode ni modo de razonamiento extendido.

## Casos de uso

- Experimentacion educativa con transformers: el modelo sirve para estudiar el funcionamiento interno de un decoder-only transformer pequeno, inspeccionar activaciones y analizar el entrenamiento from-scratch en PyTorch.
- Prototipado de pipelines de generacion de texto: util para validar infraestructura de inferencia (carga de pesos, generacion autoregresiva, muestreo) antes de escalar a modelos mayores.
- Generacion de texto a nivel de caracteres para tareas creativas controladas: por su tokenizacion caracter a caracter, puede emplearse en ejercicios de continuacion de texto con control fino sobre la salida.
- Investigacion sobre tokenizacion a nivel de caracteres: permite comparar el comportamiento de un modelo char-level frente a modelos BPE en tareas de modelado de lenguaje.
- Base para fine-tuning en dominios muy acotados: su tamano reducido facilita ajustar el modelo en datasets pequenos de texto en ingles para tareas especificas de continuacion.
- Benchmarking de infraestructura de inferencia: al ser un modelo ligero, es adecuado para medir latencia y throughput de frameworks como PyTorch o llama.cpp en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 100 MB en FP32 para los 25,5 millones de parametros; alrededor de 50 MB en FP16/BF16 y menos de 30 MB en cuantizacion INT8/INT4 (estimacion teorica, no documentada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas como RTX 3060, RTX 4090, o incluso en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: PyTorch (formato nativo); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, aunque al ser una arquitectura GPT-2 estandar podria convertirse a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Telly Oasis 1 | 25,5 M | no disponible | MIT | Hugging Face |
| GPT-2 small | 124 M | 1024 tokens | MIT | Hugging Face |
| GPT-2 medium | 355 M | 1024 tokens | MIT | Hugging Face |
| DistilGPT-2 | 82 M | 1024 tokens | MIT | Hugging Face |

Telly Oasis 1 es aproximadamente 5 veces menor que GPT-2 small (124 M) y 14 veces menor que GPT-2 medium (355 M). A diferencia de los GPT-2 de OpenAI, utiliza tokenizacion a nivel de caracteres (98 simbolos) en lugar de BPE, y no se documenta su longitud de contexto. No hay datos de rendimiento que permitan comparar calidad de generacion.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con un dataset no especificado, pueden existir sesgos heredados de los datos de entrenamiento.
- Riesgo de alucinacion: alto en terminos relativos, dado el reducido tamano del modelo y la ausencia de datos sobre alineacion o post-entrenamiento.
- Limitaciones de contexto o idioma: solo ingles a nivel de caracteres; longitud de contexto no documentada.
- Restricciones de licencia: licencia MIT, permite uso comercial sin restricciones significativas, pero el autor no ofrece garantias.
- Caveats para produccion: modelo experimental sin benchmarks publicados, sin documentacion de datos de entrenamiento ni de proceso de alineacion; no recomendado para aplicaciones en produccion sin evaluacion previa.
- El tamano del repositorio (1,3 GB) es inconsistente con el numero de parametros declarado, lo que sugiere artefactos adicionales no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/Trytellypls/telly-oasis-1
