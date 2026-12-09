# pranil00/ONIX-CodeLlama-7b-Instruct-hf-GGUF

## Resumen

ONIX-CodeLlama-7b-Instruct-hf-GGUF es una cuantizacion en formato GGUF (concretamente Q4_K_M) del modelo CodeLlama-7b-Instruct-hf publicado por Meta. El autor de esta conversion es el usuario pranil00, bajo la etiqueta "ONIX Community", y la publica con licencia Apache 2.0 heredada del modelo base. El objetivo es ofrecer una version ligera y ejecutable en hardware de consumo del conocido modelo de generacion de codigo de Meta.

CodeLlama-7b-Instruct es un transformer decoder-only derivado de Llama 2, especializado en generacion y comprension de codigo, afinado para seguir instrucciones. Esta version cuantizada reduce el peso de los pesos originales (6.738.546.688 parametros) a un fichero de aproximadamente 3,80 GB, lo que permite su despliegue en equipos con recursos limitados mediante llama.cpp u Ollama.

La relevancia de esta ficha radica en que permite evaluar rapidamente una opcion practica para tareas de asistencia a la programacion en local, sin depender de APIs externas. No obstante, conviene senalar que se trata de una cuantizacion de terceros y que la model card no aporta informacion sobre el proceso de entrenamiento original ni sobre evaluaciones de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 2) |
| Parametros totales | 6.738.546.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base CodeLlama-7b-Instruct soporta 16k tokens, segun la documentacion de Meta) |
| Tipos de cuantizacion | Q4_K_M (unica disponible en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es CodeLlama-7b-Instruct-hf, un transformer decoder-only de Meta construido sobre Llama 2 y especializado en codigo. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si hubo fases de RLHF o DPO; esa informacion corresponde al modelo original y no se reproduce aqui. La unica innovacion tecnica documentada en esta ficha es el proceso de cuantizacion Q4_K_M realizada, segun el autor, sobre Apple Silicon con Metal y verificada mediante llama.cpp.

La cuantizacion Q4_K_M es un esquema de cuantizacion de 4 bits con mezcla de precision (k-quants) que mantiene ciertas capas en mayor precision para preservar calidad. El resultado es un fichero GGUF de 3,80 GB, sustancialmente menor que los pesos en safetensors del modelo original (aproximadamente 13,5 GB en fp16). No se dispone de informacion sobre perdida de calidad respecto al modelo original.

## Capacidades

- Generacion de texto y codigo en multiples lenguajes de programacion, heredadas del modelo base CodeLlama.
- Seguimiento de instrucciones conversacionales (variante Instruct).
- Relleno de codigo (fill-in-the-middle) en el modelo base, aunque no se confirma su disponibilidad en esta cuantizacion.
- Razonamiento basico sobre fragmentos de codigo y explicaciones.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Asistente de programacion en local: el modelo puede integrarse en editores como VS Code mediante extensiones compatibles con llama.cpp u Ollama, ofreciendo autocompletado y explicaciones de codigo sin enviar datos a la nube.
- Generacion de tests unitarios: dado un fragmento de codigo, el modelo puede proponer casos de prueba en el mismo lenguaje, aprovechando su entrenamiento especializado en codigo.
- Documentacion automatica: puede generar docstrings y comentarios a partir de funciones existentes, util en tareas de mantenimiento de repositorios.
- Prototipado rapido en entornos con recursos limitados: al ocupar 3,80 GB en Q4_K_M, cabe en portatiles con GPU de consumo o incluso en CPU, lo que facilita pruebas sin infraestructura dedicada.
- Traduccion entre lenguajes de programacion: puede convertir fragmentos de un lenguaje a otro, aunque con limitaciones de contexto no confirmadas.
- Educacion y formacion: util como tutor de programacion en entornos offline, con la ventaja de que no requiere conexion a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB con la cuantizacion Q4_K_M (fichero de 3,80 GB mas overhead de contexto).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090; tambien funciona en GPUs con 6-8 GB de VRAM.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con al menos 6 GB de VRAM.
- Opciones de despliegue: Ollama (comando documentado en la model card), llama.cpp (llama-cli), y potencialmente otros runners compatibles con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ONIX-CodeLlama-7b-Instruct-hf-GGUF | 6.738.546.688 | no disponible | Apache 2.0 | GGUF | Hugging Face |
| CodeLlama-7b-Instruct-hf (original) | 6.738.546.688 | 16k (segun Meta) | Apache 2.0 (con restricciones de uso aceptable) | safetensors | Hugging Face |
| DeepSeek-Coder-6.7B-Instruct | 6.700 millones aprox. | 16k | DeepSeek License | safetensors, GGUF | Hugging Face |

No se dispone de datos de rendimiento comparativo para esta cuantizacion concreta.

## Limitaciones y advertencias

- Es una cuantizacion de terceros: la calidad puede diferir del modelo original, y no se aportan evaluaciones que lo verifiquen.
- La model card no documenta sesgos conocidos, pero al derivar de Llama 2 y CodeLlama, es probable que herede sesgos presentes en esos modelos.
- Riesgo de alucinacion en la generacion de codigo: puede producir APIs inexistentes o fragmentos sintacticamente validos pero logicamente incorrectos.
- Longitud de contexto no confirmada en esta ficha; el modelo base soporta 16k, pero la cuantizacion podria no preservarlo.
- Idiomas soportados no documentados; el modelo base esta orientado principalmente al ingles.
- Licencia Apache 2.0, pero el modelo base CodeLlama incluye una politica de uso aceptable que conviene revisar antes de un uso comercial.
- No se documentan capacidades de tool calling ni de agentes, por lo que no deberia asumirse su disponibilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/pranil00/ONIX-CodeLlama-7b-Instruct-hf-GGUF
- Modelo base: https://huggingface.co/codellama/CodeLlama-7b-Instruct-hf
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
