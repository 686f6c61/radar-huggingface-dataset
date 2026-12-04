# OpenLLM-France/Luciole-23B-Instruct-1.1

## Resumen

Luciole-23B-Instruct-1.1 es un modelo de lenguaje causal de 23.216 millones de parámetros, desarrollado por LINAGORA y el consorcio OpenLLM-France en el marco del proyecto OpenLLM France, financiado por BPI France a través del programa France 2030. Se trata de la versión afinada y alineada del modelo base Luciole-23B-Base, orientada a generación de texto conversacional y seguimiento de instrucciones en francés e inglés.

El modelo se entrena en tres fases sobre la infraestructura Jean Zay: un ajuste supervisado (SFT) sobre datos de instrucciones con trazas de razonamiento, una segunda fase SFT sin esas trazas y una alineación final de preferencias mediante Direct Preference Optimization (DPO). Los datos de post-entrenamiento cubren matemáticas, ciencia, programación, conversación general, RAG y traducción.

Su relevancia actual radica en que es uno de los pocos modelos abiertos de escala media (23B) con licencia Apache 2.0 y orientación explícita al francés, un segmento tradicionalmente dominado por modelos propietarios o por adaptaciones de modelos anglófonos. No obstante, el post-entrenamiento se realizó casi íntegramente con datos en inglés y el contexto de entrenamiento se limita a 16.384 tokens, muy por debajo de los 131.000 tokens del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Nemotron, según tags del repo) |
| Parámetros totales | 23.216.467.968 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens (entrenamiento); el base soporta 131.000 |
| Tipos de cuantización | No especificados en la información disponible; pesos en safetensors compatibles con cuantización estándar (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | Francés (fr) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 46,4 GB |
| Modelo base | OpenLLM-France/Luciole-23B-Base |
| Dataset de post-entrenamiento | OpenLLM-France/Luciole-PostTraining-Dataset-1.1 |
| Plantilla de chat | Inspirada en Qwen3-1.7B, con system prompt por defecto |
| Tokenizador | AutoTokenizer de Transformers (`<|im_start|>` / `<|im_end|>`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal denso de 23.216 millones de parámetros, construido sobre la familia Nemotron (indicado en los tags del repositorio). El modelo base Luciole-23B-Base fue preentrenado con aproximadamente un 30 % de datos en francés y una ventana de contexto extendida a 131.000 tokens; sin embargo, la fase de post-entrenamiento de esta versión Instruct se realizó sobre secuencias de 16.384 tokens, lo que reduce drásticamente el contexto efectivo respecto al base.

El entrenamiento se ejecutó en tres etapas sobre el supercomputador Jean Zay: (i) SFT sobre datos de instrucciones con trazas de razonamiento (etiquetas think), (ii) SFT sobre datos de instrucciones sin esas trazas, y (iii) alineación de preferencias con DPO. Los datos de post-entrenamiento cubren matemáticas, ciencia, programación, chat general, RAG y traducción, y se publican en el dataset Luciole-PostTraining-Dataset-1.1. La plantilla de chat sigue el formato de Qwen3-1.7B e incorpora un system prompt por defecto que identifica al asistente como Luciole, entrenado por LINAGORA y OpenLLM France. No se han publicado detalles sobre el número exacto de tokens de post-entrenamiento ni sobre la composición porcentual del dataset en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno con seguimiento de instrucciones.
- Razonamiento con trazas de pensamiento (etiquetas think) adquirido en la primera fase de SFT.
- Resolución de problemas matemáticos y científicos, aunque el propio autor advierte que se requeriría entrenamiento adicional para tareas específicas.
- Generación de código en nivel básico-intermedio, sin estar especializado en programación.
- Comprensión y generación en francés e inglés.
- Traducción entre francés e inglés, incluida en los datos de entrenamiento.
- Soporte de flujos RAG (el autor recomienda integrarlo en pipelines de recuperación para compensar su conocimiento memorizado limitado).
- No se documenta soporte explícito de tool calling, function calling ni capacidades de agente multi-paso en la información disponible.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Atención al cliente en francés: el modelo puede gestionar conversaciones multi-turno con un contexto de 16.384 tokens, suficiente para hilos de soporte típicos, y su plantilla de chat con system prompt por defecto facilita la personalización del tono y las políticas de la empresa.
- Asistente virtual corporativo en francés: al estar entrenado con datos de chat general y disponer de licencia Apache 2.0, puede desplegarse en entornos empresariales sin restricciones de uso comercial, integrándose en intranets y portales internos.
- Traducción francés-inglés en pipelines documentales: los datos de post-entrenamiento incluyen tareas de traducción, por lo que el modelo puede emplearse para traducir documentación técnica o contenidos editoriales, con revisión humana posterior.
- Generación aumentada por recuperación (RAG): el autor recomienda explícitamente integrarlo en pipelines RAG para compensar la limitada memorización de conocimiento derivada de su tamaño; encaja en asistentes sobre bases documentales con recuperación de fragmentos y contexto acotado.
- Generación de borradores de código y explicaciones técnicas: útil para autocompletar fragmentos, explicar funciones o generar tests sencillos en entornos de desarrollo internos, aunque no sustituye a modelos especializados en código.
- Asistencia educativa en matemáticas y ciencias: puede resolver problemas de nivel medio y explicar el razonamiento paso a paso gracias a las trazas de pensamiento, adecuado para plataformas de tutoría con supervisión docente.
- Investigación en PLN francófono: al publicarse los pesos, la receta de entrenamiento y el dataset, sirve como base para experimentos académicos sobre alineación y ajuste fino en francés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que el informe técnico está "coming soon" y no incluye tablas de MMLU, HumanEval, GSM8K ni métricas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 46 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 48-80 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 24-26 GB, viable en una RTX 4090 (24 GB) con margen ajustado o en A6000 (48 GB).
- VRAM estimada en cuantización de 4 bits: en torno a 13-15 GB, cabe en GPUs de consumo como RTX 4090, RTX 3090 o RTX 4080.
- GPU recomendadas para producción: A100 80 GB, H100 80 GB o L40S para FP16; A6000 o RTX 4090 para cuantizaciones de 8 y 4 bits.
- Despliegue: la model card documenta uso con Ollama y vLLM; también es compatible con llama.cpp y TGI mediante conversión a GGUF o formatos cuantizados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Luciole-23B-Instruct-1.1 | 23,2B | 16.384 | fr, en | Apache 2.0 | Hugging Face |
| Qwen3-1.7B (referencia de plantilla) | 1,7B | No disponible | Multilingüe | Apache 2.0 | Hugging Face |
| Luciole-23B-Base | 23,2B | 131.000 | fr, en | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Luciole-23B-Instruct-1.1 con alternativas de la misma categoría; la comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- El post-entrenamiento se realizó casi íntegramente con datos en inglés, pese a que el modelo base se preentrenó con aproximadamente un 30 % de francés; el rendimiento real en francés puede ser inferior al esperado por el nombre del proyecto.
- El contexto efectivo de 16.384 tokens es notablemente inferior a los 131.000 tokens del modelo base, lo que limita casos de uso con documentos largos.
- Susceptible de alucinación: el autor advierte explícitamente de que puede producir respuestas falsas.
- Capacidad de memorización limitada por el tamaño; se recomienda integrarlo en pipelines RAG para tareas que requieran conocimiento factual.
- Entrenamiento centrado en seguimiento de instrucciones; se requeriría ajuste adicional para tareas específicas de generación de código o resolución de problemas matemáticos.
- Es la primera iteración de modelos post-entrenados sobre Luciole-23B-Base; se prevén versiones futuras con mayor proporción de datos en francés.
- Debe probarse a fondo en los casos de uso objetivo antes de incorporarlo a pipelines industriales.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero no exime de las obligaciones de atribución habituales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenLLM-France/Luciole-23B-Instruct-1.1
- Modelo base: https://huggingface.co/OpenLLM-France/Luciole-23B-Base
- Dataset de post-entrenamiento: https://huggingface.co/datasets/OpenLLM-France/Luciole-PostTraining-Dataset-1.1
- Repositorio de entrenamiento: https://github.com/OpenLLM-France/Luciole-Training/tree/main/finetune
- Proyecto OpenLLM-France: https://openllm-france.fr/
- LINAGORA Labs: https://labs.linagora.com/
- Modelo de referencia de la plantilla de chat (Qwen3-1.7B): https://huggingface.co/Qwen/Qwen3-1.7B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Programa France 2030: https://www.info.gouv.fr/grand-dossier/france-2030
- BPI France: https://www.bpifrance.fr/
- Contacto del proyecto: contact@openllm-france.fr
