# positron-ai/openai_gpt-oss-120b-ingest-best-gptq

## Resumen

`positron-ai/openai_gpt-oss-120b-ingest-best-gptq` es una cuantizacion GPTQ de 4 bits del modelo `openai/gpt-oss-120b`, publicada por Positron AI para su runtime de inferencia `tron` sobre infraestructura FPGA. El artefacto esta pensado para la ruta de ingest-serving de Positron, donde se prioriza la fidelidad del runtime y el despliegue en FPGA por encima de la portabilidad a GPU de proposito general.

El modelo base es un modelo de mezcla de expertos (MoE) de OpenAI con 120.000 millones de parametros nominales, y esta cuantizacion conserva la estructura MoE con 64 expertos por token. La cuantizacion se aplica solo a los pesos (4 bits, group size 64, simetrica, `desc_act` desactivado), dejando las activaciones sin cuantizar. El repositorio ocupa 64,9 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia es acotada pero clara: permite ejecutar una version compacta del modelo base en hardware FPGA mediante el runtime `tron`, con una fidelidad medida frente al modelo original en bf16 (divergencia KL media de 0,0559 nats por token y 92,6 % de acuerdo top-1). Para inferencia general en GPU conviene comparar con el modelo original y con otros formatos cuantizados antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), base `openai/gpt-oss-120b` |
| Parametros totales | 120.000 millones (nominal, segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 4 bits (pesos 4-bit, activaciones sin cuantizar, group size 64, simetrica, `desc_act` desactivado, damp 0,05) |
| Idiomas soportados | no disponible en la model card (la evaluacion cubre ingles tecnico y cientifico, chat multi-turno, uso de herramientas, arabe, chino, japones y espanol) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion post-entrenamiento (PTQ) con GPTQ del modelo base `openai/gpt-oss-120b`, que es un transformer de mezcla de expertos. La cuantizacion se realizo con GPTQModel 5.8.0, `transformers` 4.57.6, `torch` 2.9.1 y CUDA 12.8, partiendo de pesos en bf16. Se cuantizaron unicamente los pesos a 4 bits con tamano de grupo 64 y cuantizacion simetrica, manteniendo las activaciones en precision completa y con `desc_act` desactivado. La calibracion empleo 128 muestras de un conjunto mixto multidominio con conversaciones multi-turno y longitud de secuencia 1024.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion de su dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable de este artefacto no esta en el modelo en si, sino en su orientacion al runtime `tron` de Positron sobre FPGA, con una evaluacion de fidelidad frente al original en 12.051 posiciones de token sobre 13 prompts fijos (codigo, ingles tecnico y cientifico, chat multi-turno, uso de herramientas, arabe, chino, japones y espanol).

## Capacidades

- Generacion de texto conversacional en modo chat multi-turno.
- Razonamiento tecnico y cientifico en ingles, segun los prompts de evaluacion empleados.
- Generacion y analisis de codigo (cubierto en la evaluacion de fidelidad).
- Uso de herramientas (tool use) reconocido en los prompts de evaluacion.
- Capacidades multilingues parciales: la evaluacion incluye arabe, chino, japones y espanol, aunque no se detalla el nivel de cobertura por idioma.
- Estructura MoE con 64 expertos por token.
- No se documentan en la informacion disponible capacidades de vision, audio, modo de razonamiento explicito ni soporte de agentes multi-paso.

## Casos de uso

- Despliegue en infraestructura FPGA de Positron: el artefacto esta optimizado para el runtime `tron` y la ruta de ingest-serving, por lo que su uso principal es servir el modelo base en ese hardware con pesos de 4 bits y fidelidad controlada frente al original.
- Servicio de chat conversacional multi-turno: el modelo base y la calibracion con conversaciones multi-turno lo hacen adecuado para asistentes conversacionales, siempre que se despliegue en el runtime objetivo.
- Asistencia en codigo en entornos con restricciones de memoria: la cuantizacion a 4 bits reduce el espacio de pesos respecto a bf16, lo que facilita servir un modelo de 120.000 millones de parametros en hardware con presupuesto de memoria limitado.
- Procesamiento de documentacion tecnica y cientifica en ingles: los prompts de evaluacion cubren este dominio, lo que indica un comportamiento validado en ese tipo de texto.
- Flujos con uso de herramientas: el modelo base soporta tool use y la evaluacion lo incluye, por lo que puede integrarse en pipelines que requieran llamadas a funciones.
- Atencion multilingue en arabe, chino, japones y espanol: util en escenarios con usuarios de esos idiomas, aunque la model card no detalla el rendimiento por idioma.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Publica metricas de fidelidad de la cuantizacion frente al modelo original en bf16:

| Metrica | Este build |
|---|---|
| Divergencia KL media respecto al original (nats por token, menor es mejor) | 0,0559 |
| Divergencia KL percentil 95 (media de los valores por prompt) | 0,272 |
| Acuerdo top-1 con el original | 92,6 % |

Estas cifras se midieron sobre los pesos exactos del artefacto, en hardware FPGA de Positron con el runtime `tron`, el 2026-12-30, comparando 12.051 posiciones de token sobre 13 prompts fijos. La propia model card advierte de que describen el acuerdo con el modelo original y no la precision en una tarea, y que no son comparables con mediciones de KL sobre otros textos o con otras metodologias de promedio (por ejemplo, resultados de llama.cpp sobre WikiText).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 64,9 GB en disco, pero el recuento de parametros no esta verificado y la model card no indica requisitos de memoria en GPU.
- GPU recomendadas: no disponible. El artefacto esta orientado a FPGA con el runtime `tron`, no a GPU de proposito general.
- Compatibilidad con GPU de consumo: no confirmada. La model card recomienda comparar con el modelo original y con otros formatos cuantizados antes de desplegar en GPU.
- Opciones de despliegue: runtime `tron` de Positron sobre FPGA (objetivo principal); libreria `transformers` (el repositorio declara `library_name: transformers` y pesos en safetensors). No se documentan soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| `positron-ai/openai_gpt-oss-120b-ingest-best-gptq` | 120.000 millones (nominal) | no disponible | GPTQ 4-bit, safetensors | Apache 2.0 | Orientado a FPGA y runtime `tron`; KL media 0,0559 y 92,6 % de acuerdo top-1 frente al original |
| `openai/gpt-oss-120b` (modelo base) | 120.000 millones (nominal) | no disponible | bf16 | Apache 2.0 | Referencia de fidelidad; mayor huella de memoria |
| Otros builds cuantizados de `openai/gpt-oss-120b` | 120.000 millones (nominal) | no disponible | GGUF, AWQ, etc. | Apache 2.0 | No se dispone de datos concretos de estos artefactos en la informacion proporcionada |

No se dispone de datos de benchmarks de tareas para establecer una comparativa de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Las metricas publicadas miden fidelidad frente al modelo original, no precision en tareas; no deben interpretarse como rendimiento absoluto.
- La evaluacion de fidelidad se realizo sobre solo 13 prompts fijos y 12.051 posiciones de token, por lo que la cobertura es limitada.
- La cuantizacion a 4 bits introduce divergencia respecto al original (KL media de 0,0559 nats por token y 92,6 % de acuerdo top-1), con riesgo de degradacion en tareas sensibles.
- El artefacto esta optimizado para el runtime `tron` en FPGA de Positron; su portabilidad a GPU de proposito general no esta garantizada y la model card recomienda comparar antes de desplegarlo en GPU.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma del modelo base.
- La licencia Apache 2.0 se mantiene, pero la model card indica que las restricciones de uso del modelo original siguen aplicandose.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse requisitos de VRAM a partir de el.
- La fecha de creacion del repositorio (2026-06-30) y la de actualizacion (2026-12-30) figuran en los metadatos; conviene verificar el estado actual del artefacto antes de usarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/positron-ai/openai_gpt-oss-120b-ingest-best-gptq
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
