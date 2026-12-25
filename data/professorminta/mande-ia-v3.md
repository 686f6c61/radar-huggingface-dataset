# Professorminta/mande-ia.v3

## Resumen

Mande-IA v3 es un asistente conversacional en bambara (bamanankan), frances e ingles desarrollado por Professor Issa Minta (Minta Services, Mali). Se trata de un ajuste sobre el modelo base Llama 3.2 3B Instruct de Meta: no incorpora pesos propios en el repositorio de Hugging Face, sino que distribuye un `Modelfile` de Ollama con prompt de sistema y parametros de generacion adaptados.

El modelo resuelve la falta de herramientas de IA en lengua bambara para usuarios de Mali, priorizando respuestas en frases cortas, vocabulario sencillo y ejemplos locales, y funcionamiento 100 % offline tras la descarga inicial (unos 2 GB). Con un contexto de 4096 tokens, temperatura 0.5 y cuantizacion propia de Ollama, esta pensado para ordenadores personales con 8 GB de RAM (16 GB recomendados).

Es relevante ahora por su enfoque practico: bajo coste de despliegue, licencia Llama 3.2 Community y existencia de una version superior (Mande-IA v4, basada en Llama 3.1 8B). No obstante, el autor reconoce que el bambara "todavia puede contener errores", sin datos de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | Aproximadamente 3 mil millones (base Llama 3.2 3B); no se especifica el numero exacto en el repositorio |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | Cuantizacion gestionada por Ollama (tipos no detallados); descarga de ~2 GB |
| Idiomas soportados | bm (bambara/bamanankan), fr, en |
| Licencia | Llama 3.2 Community License ("Built with Llama") |
| Formato de pesos | No se alojan pesos en el repositorio de Hugging Face; se distribuye Modelfile para Ollama |

## Arquitectura y entrenamiento

Mande-IA v3 se apoya en el modelo base meta-llama/Llama-3.2-3B-Instruct, con la arquitectura transformer densa original de Meta. El ajuste realizado por el autor no esta documentado en detalle: no se especifican volumen de datos, composicion del dataset, tecnicas de RLHF/DPO ni carga del entrenamiento. Lo que si se publica es el `Modelfile` completo en el repositorio, que incluye el prompt de sistema y los parametros de generacion (temperatura 0.5, contexto 4096).

No se describe ninguna innovacion tecnica adicional (atencion lineal, decodificacion especulativa, MoE, SSM). El autor tambien mantiene un dataset publico de lexico bambara (`Professorminta/mande-ia-bambara-lexicon`), que sugiere la naturaleza de los recursos lingueisticos empleados, pero sin relacion cuantitativa con el entrenamiento.

## Capacidades

- Generacion de texto conversacional en bambara (bamanankan), frances e ingles.
- Deteccion del idioma de entrada: responde en el idioma del mensaje recibido.
- Procesamiento de entradas tecleadas rapidamente y sin tildes ni acentos (por ejemplo, "bjr", "slt", "i ni ce").
- Estilo simplificado: frases cortas, vocabulario sencillo y ejemplos contextualizados en Mali.
- Nivel base de Llama 3.2 3B Instruct: razonamiento, respuesta general, matematicas y algo de codigo (no destacados por el autor en la model card).
- Bajas alucinaciones nota que el autor afirma "dice cuando no sabe", pero sin dato verificable.
- Ejecucion completamente offline tras descarga inicial.
- No se documenta tool calling, function calling, modo agentes, vision, audio ni capacidades multimodales.

## Casos de uso

- Atencion al cliente en bambara: el modelo responde en el idioma del usuario con contexto de 4096 tokens, suficiente para conversaciones multi-turno cortas en puntos de venta o servicios locales de Mali.
- Educacion basico en ordenadores modestos: al ejecutarse con 8 GB de RAM y sin internet, puede usarse en aulas o centros con conectividad limitada.
- Traduccion utilitaria bambara-frances-ingles: por su deteccion automatica del idioma y su entrenamiento sobre Llama 3.2 3B Instruct, sirve para traducir mensajes y tutoria linguistica.
- Procesamiento de consultas con texto casual o sin tildes: la model card indica que entiende abreviaturas y mensajes escritos rapidamente, util en chats y mensajeria de bajo recurso.
- Demos o prototipos de IA para idiomas africanos: el repositorio incluye `Modelfile`, Space de chat con WebGPU y codigo fuente en GitHub, lo que facilita replicar y adaptar la experiencia.
- Formacion de desarrolladores locales: el autor ofrece un modulo de formacion (Minta Academy, modulo 8) para instalar y construir asistentes propios con Ollama.
- Integracion en un asistente offline de escritorio: el despliegue con `ollama run professor-minta/mande-ia.v3` exige solo una descarga de ~2 GB y funciona sin red posteriormente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni evaluaciones especificas en bambara.

## Requisitos de hardware

- Memoria: minimo 8 GB de RAM; 16 GB recomendados (segun la model card, probablemente para el modelo o para combinar con v4).
- VRAM estimada en inferencia: no se especifica. La cuantizacion redistribuida por Ollama ocupa ~2 GB de descarga, por lo que un modelo cuantizado de 3B puede caber en GPU consumer con 4 GB o mas, aunque la model card no lo detalla.
- GPU recomendadas: no disponible; el autor no indica GPU concretas ni requisitos de aceleracion.
- Despliegue: Ollama (metodo oficial). Existe ademas un Space de chat con WebGPU (sin instalacion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros base | Contexto | Idiomas declarados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mande-IA v3 (este) | Llama 3.2 3B Instruct | 4096 tokens | bm, fr, en | Llama 3.2 Community | Ollama + Space |
| Mande-IA v4 | Llama 3.1 8B Instruct | no disponible en esta ficha | no disponible | Llama 3.1 Community (por modelo base) | Ollama + HF |
| Llama 3.2 3B Instruct | 3B | 128K tokens (segun documentacion de Meta, no verificada en el repositorio) | multilingue, no incluye bambara especificamente | Llama 3.2 Community | HF |
| Llama 3.1 8B Instruct | 8B | 128K tokens (documentacion de Meta) | multilingue | Llama 3.1 Community | HF |

No se han identificado otros modelos comparables centrados en bambara a partir de la informacion disponible.

## Limitaciones y advertencias

- El bambara "todavia esta en mejora" y puede contener errores, segun el autor; anima a contribuir en data.mintaservices.com.
- Al operar offline, no conoce noticias, clima ni precios actuales.
- Riesgo de alucinacion: el autor advierte que puede equivocarse y recomienda consultar a profesionales para salud, dinero o temas legales.
- Contexto de 4096 tokens, que puede limitar conversaciones o documentos largos en comparacion con el contexto nativo de Llama 3.2 (128K en la documentacion de Meta, no verificado aqui).
- Licencia Llama 3.2 Community: se deben cumplir los terminos de Meta, incluida la clausula de "Built with Llama", la politica de uso aceptable y las restricciones de redistribucion.
- No se documenta cuantizacion ni formato de pesos propio; la distribucion se realiza a traves de Ollama, lo que ata el despliegue a ese runtime salvo que se reconstruya el modelo a partir del modelo base.
- No hay evaluaciones cuantitativas de calidad en bambara publicadas; la afirmacion sobre la honestidad del modelo ("dice cuando no sabe") no esta medida.

## Enlaces

- Hugging Face: https://huggingface.co/Professorminta/mande-ia.v3
- Modelo v4: https://huggingface.co/Professorminta/mande-ia.v4
- Pagina en Ollama: https://ollama.com/professor-minta/mande-ia.v3
- Chat WebGPU (Space): https://huggingface.co/spaces/Professorminta/mande-ia-chat
- Servicio online: https://ia.mintaservices.com
- Dataset de lexico bambara: https://huggingface.co/datasets/Professorminta/mande-ia-bambara-lexicon
- Codigo fuente: https://github.com/Professor-minta/Mande-IA
- Formacion (Minta Academy, modulo 8): https://mintaservices.com/academy/08-ollama-mande-ia.html
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Contacto: mailto:contact@mintaservices.com
- Sitio del autor: https://mintaservices.com
- Contribucion de datos: https://data.mintaservices.com
