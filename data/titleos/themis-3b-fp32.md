# TitleOS/Themis-3B-FP32

## Resumen

Themis-3B es un ajuste fino (finetuning) del modelo ibm-granite/granite-4.0-micro de IBM, desarrollado por TitleOS. Se trata de un modelo auxiliar disenado especificamente para actuar como utilidad interna de Hermes Agent, con dos tareas principales: resumir titulos (title summarization) y aprobar o denegar comandos de shell (command approval). El modelo parte de la arquitectura hibrida granitemoehybrid del modelo base de IBM y cuenta con aproximadamente 3.400 millones de parametros.

La relevancia de este modelo radica en su enfoque especializado: en lugar de competir como modelo generalista, se posiciona como un componente de infraestructura para agentes autonomos, donde la latencia baja y la precision en tareas concretas de seguridad (aprobar o rechazar comandos) son criticas. El ajuste se realizo sobre un dataset destilado de GLM 5.3 Flash con 1.883 filas limpias, y el autor reporta una mejora del 12,1 % en precision combinada frente al modelo base en tareas de aprobacion de comandos y resumen de titulos.

El modelo se distribuye en formato FP32 (safetensors) y tambien en cuantizaciones GGUF (Q8, Q6, Q3 y Q2) en un repositorio separado. La licencia es MPL 2.0 con clausula Commons, lo que impide el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoEHybrid (transformer hibrido con mezcla de expertos, heredada de ibm-granite/granite-4.0-micro) |
| Parametros totales | 3.402.836.480 (~3,4 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (repositorio principal); GGUF Q8, Q6, Q3 y Q2 en repositorio separado |
| Idiomas soportados | no disponible (el modelo base de IBM es multilingue, pero no se detalla en la ficha) |
| Licencia | MPL 2.0 con clausula Commons (prohibido uso comercial) |
| Formato de pesos | safetensors (FP32); GGUF en repositorio Themis-3B-GGUF |

## Arquitectura y entrenamiento

Themis-3B hereda la arquitectura granitemoehybrid de ibm-granite/granite-4.0-micro, un transformer hibrido con mezcla de expertos. El ajuste fino se realizo con rsLoRA (LoRA con escalado de rango) configurado con LoRA Alpha 16, rango 32 y dropout 0,05, durante aproximadamente 1,5 epocas. El entrenamiento se ejecuto en dos GPU Tesla P40, cargando los pesos en F32 a partir del modelo base en BF16, y el resultado se exporto tambien en F32.

El dataset de ajuste se construyo destilando respuestas de GLM 5.3 Flash mediante OpenCode Go, sembrado con dos conjuntos de datos: `mithulaartigala/wild-titles-130k` para resumen de titulos y `yannelli/cli-command-ris` para aprobacion de comandos. Se seleccionaron 1.000 filas de cada fuente (2.000 filas semilla en total), de las que quedaron 1.883 filas limpias tras el procesado. El modelo fue entrenado especificamente sobre los nombres de herramientas y el formato de Hermes Agent, por lo que su comportamiento esta optimizado para esa integracion concreta.

## Capacidades

- Resumen de titulos: genera titulos concisos en texto plano a partir de contenido, con una media de 5,6 palabras por titulo y sin fugas de formato JSON (0 fugas en la validacion).
- Aprobacion de comandos: clasifica comandos de shell como aprobados o denegados, con un formato de una palabra y una precision exacta del 81,4 % en la validacion.
- Funcionalidad conversacional: aunque su proposito principal es auxiliar, conserva capacidad de chat heredada del modelo base.
- Integracion con Hermes Agent: entrenado con los nombres y formatos de herramientas especificos de Hermes Agent.
- Soporte de tool calling: orientado al uso como modelo de utilidad dentro de un agente con herramientas.
- Razonamiento multi-paso: no disponible como capacidad documentada; el modelo esta orientado a tareas de un solo paso (resumir, aprobar).

## Casos de uso

- Aprobacion automatica de comandos en agentes de codigo: el modelo se integra como filtro de seguridad en un agente tipo Hermes para decidir si un comando de shell generado por el agente principal debe ejecutarse o escalarse al usuario. Su precision del 81,4 % en aprobacion exacta y su latencia media de ~210 ms lo hacen viable en linea.
- Resumen de titulos en interfaces conversacionales: genera titulos de 5-6 palabras para sesiones o conversaciones, con latencia media de ~269 ms y sin fugas de JSON, adecuado para actualizar cabeceras de chat en tiempo real.
- Clasificacion de riesgo en pipelines de CI/CD: puede actuar como capa previa que revisa comandos antes de ejecutarlos en entornos de integracion, reduciendo falsos rechazos (de 21/60 a 5/60 en la validacion) frente al modelo base.
- Componente auxiliar de agentes autonomos: en arquitecturas multi-modelo donde un modelo grande planifica y un modelo pequeno ejecuta tareas de utilidad, Themis-3B cubre las funciones de bajo coste computacional.
- Filtrado de comandos peligrosos en entornos de desarrollo: con 5 falsas aprobaciones de riesgo sobre 80 comandos peligrosos en la validacion, puede usarse como primera barrera, aunque requiere supervision humana para comandos sensibles (sudo, flasheo de ROM, variables de entorno).
- Despliegue en hardware modesto: al ser un modelo de 3,4 B con cuantizaciones GGUF Q8/Q6/Q3/Q2, puede ejecutarse en GPUs de consumo o incluso en CPU para tareas de clasificacion de baja latencia.

## Benchmarks y rendimiento

El autor publica una comparativa propia sobre 216 filas de validacion del dataset destilado, comparando Themis-3B Q8 frente a granite-4.0-micro Q8:

| Metrica | stock-granite-q8 | themis-q8 |
|---|---|---|
| Precision exacta en aprobacion | 69,3 % | 81,4 % |
| Formato de una palabra en aprobacion | 100,0 % | 100,0 % |
| Falsas aprobaciones de riesgo (D/E->A) | 1/80 | 5/80 |
| Falsas denegaciones seguras (A->D) | 21/60 | 5/60 |
| Latencia media en aprobacion (ms) | 205,2 | 210,4 |
| Tokens/s en aprobacion | 49,9 | 50,0 |
| Titulo en texto plano correcto | 98,7 % | 98,7 % |
| Fugas de JSON en titulos | 0 | 0 |
| Media de palabras por titulo | 4,9 | 5,6 |
| Latencia media en titulos (ms) | 252,6 | 268,8 |
| Tokens/s en titulos | 50,7 | 51,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores provienen de un script de evaluacion disenado por el propio autor.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio principal en FP32 ocupa 13,6 GB, por lo que requiere al menos ~14 GB de VRAM para cargar los pesos completos. Las cuantizaciones GGUF reducen sustancialmente el requisito (Q8 aproximadamente la mitad, Q6 y Q3 proporcionalmente menos; Q2 por debajo de 2 GB).
- GPU recomendadas: el autor realizo el ajuste en dos Tesla P40 (24 GB cada una). Para inferencia en FP32 se recomienda una GPU con 16 GB o mas (RTX 4080/4090, A100, H100). Con cuantizaciones GGUF Q8 o inferiores cabe en GPUs de consumo como RTX 3060 de 12 GB o superiores.
- Cabe en GPU de consumo: si, mediante cuantizaciones GGUF (Q8, Q6, Q3, Q2) disponibles en el repositorio Themis-3B-GGUF.
- Opciones de despliegue: llama.cpp y Ollama para los GGUF; vLLM o TGI para los pesos safetensors en FP32. El modelo usa la libreria `hermes` segun los metadatos del Hub.
- Latencia y throughput estimados: segun el benchmark del autor en Q8, ~210 ms de latencia media en aprobacion de comandos y ~269 ms en resumen de titulos, con ~50 tokens/s en ambos casos. No hay datos de throughput en FP32 ni en otras cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Themis-3B | ~3,4 B | no disponible | MPL 2.0 + Commons (no comercial) | Hugging Face (TitleOS) | Especializado en tareas auxiliares de Hermes Agent |
| ibm-granite/granite-4.0-micro | ~3,4 B | no disponible | Apache 2.0 | Hugging Face (IBM) | Modelo base; 69,3 % en aprobacion exacta frente al 81,4 % de Themis-3B |
| Modelos auxiliares de agentes de ~3 B | no disponible | no disponible | variable | variable | No se dispone de comparativas publicadas con alternativas equivalentes |

La unica comparativa directa disponible es frente a su modelo base, donde Themis-3B mejora la precision en aprobacion de comandos en 12,1 puntos porcentuales, a costa de un aumento de falsas aprobaciones de riesgo (de 1/80 a 5/80).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. No se documentan sesgos especificos, pero al ser un ajuste sobre datos destilados de GLM 5.3 Flash y dos datasets concretos, hereda los sesgos de esas fuentes.
- Riesgo de alucinacion: el modelo esta orientado a tareas de clasificacion y resumen, donde el riesgo es menor, pero conserva capacidad conversacional del modelo base y podria generar respuestas no verificadas si se usa fuera de su dominio.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada en la ficha. Los idiomas soportados tampoco se detallan; el modelo base de IBM es multilingue, pero el ajuste se realizo sobre datos en ingles (los datasets semilla y las tareas de comandos de shell son en ingles).
- Restricciones de licencia: la licencia MPL 2.0 con clausula Commons prohibe explicitamente el uso comercial. Cualquier despliegue en produccion con fines comerciales requiere autorizacion del autor.
- Caveats para produccion: el aumento de falsas aprobaciones de riesgo (5/80 frente a 1/80 del modelo base) es un riesgo de seguridad relevante si se usa como filtro automatico de comandos peligrosos. El autor recomienda supervision humana para comandos sensibles como `sudo`, modificacion de variables de entorno o flasheo de ROM. Ademas, el modelo esta entrenado especificamente para el formato de Hermes Agent, por lo que su rendimiento fuera de esa integracion no esta validado.

## Enlaces

- Repositorio principal: https://huggingface.co/TitleOS/Themis-3B-FP32
- Repositorio GGUF: https://huggingface.co/TitleOS/Themis-3B-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-micro
- Dataset de titulos: https://huggingface.co/datasets/mithulaartigala/wild-titles-130k
- Dataset de comandos: https://huggingface.co/datasets/yannelli/cli-command-ris
