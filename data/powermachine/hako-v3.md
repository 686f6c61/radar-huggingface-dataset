# PowerMachine/HAKO-v3

## Resumen

HAKO-v3 (Hybrid Attention Kohonen Orchestrator, v3) es un modelo publicado por el usuario PowerMachine en Hugging Face, presentado por su autor como una "evolución matemática" de sus versiones anteriores HAKO-v2 y HAKO-v1, que según la model card se incluyen intactas en el repositorio. No se trata de un modelo de lenguaje convencional entrenado con el pipeline habitual de preentrenamiento y ajuste fino, sino de un sistema híbrido que combina un modelo fuente GPT-2 con atención GQA (denominado "gpt2g"), un mecanismo de enrutamiento (RouterGQA) y una red SOM (Self-Organizing Map) con variantes GHSOMV3, además de un componente de difusión DDPM que opera sobre latentes de DINOv2.

La propuesta del autor se articula en torno a tres novedades respecto a la versión anterior: un esquema de penalización por repetición en tres niveles (T-REP3) que actúa en generación, en la selección de la BMU del SOM y en el enrutamiento; el uso del modelo fuente como orquestador que participa en todas las rutas para garantizar el intercambio de información; y una cadena DINOv2, difusión y SOM en la que las muestras denoizadas alimentan el entrenamiento de la red SOM. El repositorio mantiene cuantización int4 mediante helpers publicados como P-DEC.

La relevancia de esta ficha es limitada desde el punto de vista de evaluación práctica: el repositorio no declara licencia, idiomas, pipeline ni resultados de benchmarks estándar, y el tamaño del repo (0,3 GB) es coherente con un conjunto de pesos pequeños y artefactos auxiliares más que con un modelo de gran escala. La información disponible es insuficiente para validar las afirmaciones técnicas del autor de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: GPT-2 con atención GQA (modelo fuente), enrutador RouterGQA, red SOM/GHSOMV3 y difusión DDPM sobre latentes DINOv2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (helpers P-DEC publicados) |
| Idiomas soportados | no disponible (la model card menciona 20 preguntas de evaluación en PT-BR) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repo contiene helpers P-DEC y artefactos de entrenamiento; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura descrita combina varios componentes. El modelo fuente es un GPT-2 con atención de consultas agrupadas (GQA), etiquetado como "gpt2g", que actúa como orquestador y entrena un roteador (RouterGQA) con etiquetas de responsabilidad por QE. Sobre esta base se añade una red SOM con variante GHSOMV3 novelty-weighted, que incorpora una penalidad sin dimensión y decaimiento cosenoidal. El tercer bloque es una DiffusionGame basada en DDPM con un esquema T-CURRICULUM, entrenada sobre latentes de DINOv2, cuyas muestras denoizadas se incorporan al entrenamiento de la SOM mediante una mezcla beta con pseudo-muestras.

El esquema de penalización por repetición T-REP3 opera en tres niveles: en la generación (CTRL, bloqueo de n-grama y penalizaciones de presencia y frecuencia), en la selección de la BMU del SOM (con ponderación por novedad) y en el enrutamiento (penalización de ruta repetida). La model card menciona métricas QE/TE/U-matrix/hits/dW por época, verificaciones M1-M4, comparación lado a lado V2 frente a V3, 20 preguntas en PT-BR con respuestas crudas y una ablación estilo V2, además de telemetría JSONL en cinco flujos. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto mediante el modelo fuente GPT-2 con GQA, condicionada por el orquestador y el enrutador.
- Enrutamiento adaptativo de consultas mediante RouterGQA con etiquetas de responsabilidad.
- Agrupación y organización de representaciones mediante red SOM/GHSOMV3 con penalización por novedad.
- Generación y denoización de latentes visuales mediante difusión DDPM sobre latentes DINOv2.
- Control de repetición en generación mediante bloqueo de n-grama y penalizaciones de presencia y frecuencia.
- Evaluación cualitativa en portugués de Brasil (20 preguntas incluidas en la model card).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible más allá de la mención al PT-BR.
- Modo de razonamiento explícito (etiquetas think), visión o audio: no disponible.

## Casos de uso

- Investigación sobre enrutamiento híbrido: el modelo permite estudiar cómo un enrutador entrenado con etiquetas de responsabilidad distribuye consultas entre componentes, útil para experimentos académicos sobre orquestación de módulos.
- Experimentación con mapas autoorganizados: la variante GHSOMV3 con ponderación por novedad y decaimiento cosenoidal sirve para probar técnicas de agrupación con penalización por repetición en representaciones.
- Estudio de control de repetición en generación: el esquema T-REP3 en tres niveles es un banco de pruebas para comparar estrategias de bloqueo de n-grama y penalizaciones de presencia y frecuencia.
- Prototipado de pipelines multimodales ligeros: la cadena DINOv2, difusión y SOM puede emplearse para explorar la generación de pseudo-muestras que alimenten un agrupador, con un coste de cómputo bajo (repo de 0,3 GB).
- Reproducción de experimentos publicados: la model card documenta métricas por época, verificaciones M1-M4 y una ablación estilo V2, lo que facilita replicar el protocolo de evaluación del autor en un entorno controlado.
- Docencia y divulgación: la inclusión de las versiones v1 y v2 intactas junto a la v3 permite ilustrar la evolución de un diseño híbrido entre versiones con artefactos comparables.
- Evaluación cualitativa en portugués de Brasil: las 20 preguntas con respuestas crudas incluidas permiten inspeccionar el comportamiento del sistema en ese idioma sin necesidad de infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona métricas internas (QE, TE, U-matrix, hits, dW por época, verificaciones M1-M4 y una comparación V2 frente a V3), pero no proporciona valores numéricos ni comparaciones con modelos estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (0,3 GB) sugiere que los pesos y artefactos caben holgadamente en GPUs de consumo, pero no se especifica el número de parámetros ni el consumo real.
- GPU recomendadas: no disponible. Por el tamaño del repo, cualquier GPU con al menos unos pocos GB de VRAM podría alojar los artefactos, pero no hay confirmación del autor.
- ¿Cabe en GPU de consumo? Probablemente sí, dado el tamaño del repositorio, aunque no se confirma en la información disponible.
- Opciones de despliegue: la model card indica la entrada `python3 -m hako_v3.run_v3 --start 0`, lo que apunta a ejecución mediante script Python propio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (sistemas híbridos con SOM y difusión sobre GPT-2) ni datos de rendimiento que permitan una comparación rigurosa con alternativas.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se especifican condiciones de uso comercial, redistribución ni modificación, lo que impide un uso en producción sin aclaración previa del autor.
- Falta de datos verificables: no hay número de parámetros, contexto, idiomas soportados ni benchmarks estándar, por lo que las afirmaciones de la model card no pueden validarse de forma independiente.
- Terminología no estándar: conceptos como "QE", "TE", "M1-M4" o "P-DEC" no se definen en la información disponible, lo que dificulta la reproducibilidad por terceros.
- Riesgo de alucinación: al apoyarse en un modelo fuente GPT-2, es esperable un comportamiento generativo limitado y propenso a incoherencias en textos largos, aunque no se documenta explícitamente.
- Cobertura lingüística incierta: la única evidencia de idioma es la evaluación en PT-BR; no se confirma el rendimiento en castellano ni en otros idiomas.
- Madurez del proyecto: con cero descargas y cero likes en el momento de la consulta, no existe validación por parte de la comunidad ni informes de uso en producción.
- Dependencia de componentes auxiliares: el sistema requiere ejecutar el pipeline completo (modelo fuente, enrutador, SOM y difusión), lo que complica su integración en infraestructuras de inferencia convencionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PowerMachine/HAKO-v3
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos asociados a este modelo.
