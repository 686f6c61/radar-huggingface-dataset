# yusuf1789/gemma-4-E4B-tr-tool-dpo

## Resumen

`yusuf1789/gemma-4-E4B-tr-tool-dpo` es un modelo de lenguaje derivado de `google/gemma-4-E4B-it`, publicado en Hugging Face por el usuario yusuf1789 el 30 de diciembre de 2026. Se trata de un fine-tuning orientado a turco con entrenamiento de preferencias mediante DPO (Direct Preference Optimization), especializado en tool calling y function calling para aplicaciones de tipo agente. Los pesos se distribuyen en formato safetensors ya fusionados (tag `merged`), listos para inferencia con `text-generation` y uso conversacional.

El modelo no parte de cero: hereda la arquitectura Gemma 4 en su variante E4B (etiqueta "effective 4B"), lo que implica un transformer de última generación de Google disenado para despliegue eficiente. El objetivo declarado es mejorar la fiabilidad de las llamadas a herramientas en turco, un nicho poco cubierto por los modelos generalistas, mientras se preserva el soporte de ingles (`en`) y turco (`tr`) segun los tags de la model card.

Su relevancia ahora es limitada pero real: es un experimento comunitario temprano sobre Gemma 4 para un caso de uso concreto (agentes en turco) con casi ninguna traccion publica (0 descargas y 0 likes en el momento de la ficha), por lo que debe evaluarse con cautela y validacion propia antes de considerar su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4, variante E4B); detalles internos no disponibles |
| Parametros totales | No disponible (la denominacion E4B apunta a un modelo de ~4B efectivos; cifra exacta no publicada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, presumiblemente precision completa o bf16; no se listan versiones GGUF ni cuantizadas) |
| Idiomas soportados | Turco (`tr`) e ingles (`en`), segun los tags de la model card |
| Licencia | Gemma (terminos de la Licencia Comunitaria de Gemma, segun el tag `license:gemma`; el campo de licencia estructurado figura como no disponible) |
| Formato de pesos | safetensors (repositorio fusionado, tag `merged`) |

## Arquitectura y entrenamiento

El modelo se construye sobre `google/gemma-4-E4B-it`, la variante instruct de la familia Gemma 4 de Google, marcada en el repositorio como `base_model` y `base_model:finetune`. La arquitectura interna de Gemma 4 no se detalla en la informacion disponible, por lo que no se pueden confirmar innovaciones concretas como atencion lineal o decodificacion especulativa en esta ficha.

El procedimiento de adaptacion consta de un fine-tuning especifico para tool calling en turco y una fase final de DPO sobre datos de preferencias, segun los tags `tool-calling`, `function-calling` y `dpo`. El tag `merged` indica que los adaptadores se han fusionado en los pesos finales, de modo que el checkpoint se puede cargar directamente con bibliotecas de Hugging Face Transformers. No se publica informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, el numero de pasos de DPO ni los hiperparametros empleados.

## Capacidades

- Generacion de texto conversacional multi-turno en turco e ingles.
- Tool calling y function calling: formateo de llamadas a herramientas segun el esquema del modelo base Gemma 4 IT, reforzado mediante DPO.
- Uso en flujos de agente: el modelo esta etiquetado explicitamente con `agent`, lo que indica intencion de uso en pipelines de razonamiento con herramientas.
- Razonamiento multi-paso dentro de bucles de agente sobre llamadas a herramientas.
- Capacidades heredadas de `gemma-4-E4B-it` (codigo, matematicas, seguimiento de instrucciones): no verificadas ni documentadas en la informacion disponible.
- Capacidad de vision o audio: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Asistentes de atencion al cliente en turco con ejecucion de acciones: el modelo puede gestionar conversaciones multi-turno e invocar herramientas internas (consultar pedidos, abrir tickets, cambiar estados) gracias al entrenamiento especifico en tool calling.
- Orquestacion de APIs en backend de producto: integrable como capa de seleccion de herramientas en pipelines de agentes para usuarios turcoparlantes, donde modelos generalistas suelen degradar los esquemas JSON.
- Automatizacion de flujos internos (RPA conversacional): parseo de peticiones en lenguaje natural en turco hacia acciones sobre sistemas de RRHH, facturacion o inventario con function calling.
- Prototipado de agentes de codigo con herramientas: al heredar la variante IT de Gemma 4, puede usar funciones como busqueda, ejecucion de comandos o lectura de ficheros en entornos de desarrollo experimentales.
- Extraccion estructurada bilingue turco-ingles: generacion de JSON controlado para formularios, clasificacion de solicitudes y enrutado de tickets hacia sistemas backend.
- Bot de soporte tecnico en centros de ayuda turcos: combinacion de generacion de respuesta y llamadas a knowledge base o sistemas de soporte, con contexto conversacional gestionado por el orquestador externo.
- Evaluacion comparativa de DPO aplicado a tool calling: util como referencia de investigacion para medir el efecto de DPO sobre la fiabilidad de llamadas a herramientas en un idioma minoritario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones especificas de tool calling (por ejemplo, BFCL o API-Bank), ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por la denominacion E4B (~4B efectivos) cabe esperar ordenes de ~8-10 GB en bf16/fp16 y ~3-5 GB en cuantizacion 4 bits, pero son estimaciones no verificadas.
- GPU recomendadas: no disponibles en la informacion; por tamano aparente, cabria en GPUs consumer de gama alta (RTX 4090, 3090) en cuantizacion y en A10/L4/A100 para precision completa.
- Cabida en GPU consumer: probable en tarjetas con >=8 GB en cuantizacion, aunque no confirmado por el autor.
- Despliegue: al ser safetensors fusionados, es compatible con Transformers, vLLM y TGI; no se listan repositorios GGUF ni integraciones con llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling en turco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yusuf1789/gemma-4-E4B-tr-tool-dpo` | No disponible (variante E4B) | No disponible | Si (objetivo declarado) | Gemma | 0 descargas, 0 likes |
| `google/gemma-4-E4B-it` (modelo base) | No disponible (variante E4B) | No disponible | Si (generico) | Gemma | Publico en Hugging Face |
| Fine-tunes comunitarios de Gemma para turco | No disponible | No disponible | No disponible | Variable | No disponible |
| Llama 3.x 3B/8B Instruct | 3B / 8B | 128k (modelo base) | Parcial, no especifico en turco | Llama Community | Publico |

Los datos comparativos concretos sobre rendimiento no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio con cero descargas y cero likes: sin validacion comunitaria publica ni evaluaciones reproducibles.
- Riesgo de alucinacion en argumentos de herramientas: el DPO puede haber sobreajustado a patrones del dataset de preferencias, con riesgo de esquemas incorrectos o llamadas inexistentes.
- Idiomas limitados a turco e ingles segun los tags; comportamiento fuera de esos idiomas no documentado.
- Longitud de contexto no documentada: puede diferir del modelo base o degradarse tras el fine-tuning.
- Licencia Gemma: existen restricciones y obligaciones de uso comercial (prohibiciones de uso y politica de uso prohibido) que deben revisarse antes de su empleo en produccion.
- Estado de fusión (`merged`) sin documentacion de si los pesos resultantes coinciden en calidad con la fase pre-fusión.
- Modelo base reciente (Gemma 4): ecosistema de herramientas (llama.cpp, cuantizaciones GGUF, Ollama) puede no estar completo.
- Ausencia de ficha tecnica descriptiva mas alla de los tags: sin hiperparametros ni datos de entrenamiento no es posible auditar sesgos ni trazabilidad de datos.
- No recomendado sin validacion propia en produccion: usarlo como punto de partida experimental.

## Enlaces

- Hugging Face: https://huggingface.co/yusuf1789/gemma-4-E4B-tr-tool-dpo
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- No se han encontrado en la informacion disponible otros enlaces (papers, blogs, repositorios ni demos).
