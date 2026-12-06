# quynzz/threadrop-qwen3.5-4b-sales-r2

## Resumen

Threadrop-Qwen3.5-4B-Sales-R2 es un adaptador LoRA (PEFT) publicado por el usuario quynzz sobre el modelo base Qwen/Qwen3.5-4B. Se trata de un ajuste fino supervisado (SFT) orientado, por su nombre, a tareas de ventas ("sales"), y la segunda iteracion ("r2") de una serie de adaptadores. El repositorio contiene unicamente los pesos del adaptador en formato safetensors (0,1 GB), no el modelo completo, por lo que su uso requiere descargar y cargar el modelo base Qwen3.5-4B y aplicar el adaptador encima.

El modelo se distribuye con la libreria PEFT y la pipeline de text-generation, y fue entrenado con las herramientas del ecosistema Hugging Face (transformers, trl). La model card es practicamente una plantilla sin rellenar: no documenta datos de entrenamiento, hiperparametros, evaluacion ni uso previsto, por lo que la mayor parte de las especificaciones tecnicas no estan disponibles.

Su relevancia es limitada y experimental: cuenta con cero descargas y cero likes en el momento de la consulta, y no aporta informacion verificable sobre calidad o comportamiento. Debe tratarse como un artefacto de investigacion temprana, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer Qwen3.5-4B |
| Parametros totales | no disponible (adaptador de 0,1 GB; el modelo base Qwen3.5-4B tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no documentada en la card) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones que soporte Qwen3.5-4B) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado mediante SFT con la libreria TRL sobre el modelo base Qwen/Qwen3.5-4B. La arquitectura subyacente corresponde, por tanto, al transformer denso de Qwen3.5-4B, pero la model card no describe la arquitectura del modelo base, el rango del adaptador, las capas objetivo ni la configuracion de entrenamiento.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos, el regimen de precision (fp16, bf16, etc.) ni si se aplicaron tecnicas de alineacion adicionales como RLHF o DPO. La unica referencia tecnica concreta es la version de PEFT utilizada (0.22.0) y la cita generica al calculador de impacto de Lacoste et al. (2019), que forma parte de la plantilla estandar y no aporta datos reales del entrenamiento.

## Capacidades

- Generacion de texto condicionada por el ajuste SFT sobre el modelo base Qwen3.5-4B.
- Especializacion declarada (por el nombre del repositorio) en tareas de ventas; no hay documentacion que detalle que tareas concretas cubre.
- Herencia de las capacidades del modelo base (razonamiento, codigo, matematicas, multilingue), aunque no se verifica en la card que el ajuste las preserve.
- Soporte de tool calling: no disponible en la documentacion del adaptador.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentacion del adaptador.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles para este adaptador.

## Casos de uso

- Prototipado de asistentes de ventas: cargar el modelo base Qwen3.5-4B y aplicar el adaptador para experimentar con respuestas orientadas a comerciales, siempre validando la calidad con datos propios antes de cualquier uso real.
- Investigacion sobre ajuste fino con LoRA: usar el adaptador como ejemplo de SFT con TRL y PEFT para estudiar como se comporta un ajuste de bajo rango sobre un modelo de 4B.
- Generacion de borradores de correos comerciales: integrar el modelo en un script de generacion de texto para producir plantillas de mensajes de venta que un humano revise despues.
- Clasificacion o resumen de conversaciones de ventas: emplear el adaptador en pipelines de procesamiento de transcripciones para extraer senales de interes, con supervision humana.
- Experimentos de evaluacion comparativa: comparar las salidas del adaptador frente al modelo base sin ajustar para medir el efecto del SFT en el dominio de ventas.
- Base para un ajuste posterior: partir de este LoRA como punto de inicio para un nuevo ciclo de entrenamiento con datos propios, dado que el repositorio es pequeno (0,1 GB) y facil de versionar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el modelo base Qwen3.5-4B requiere, en estimaciones tipicas para un transformer de 4B, entre 8 y 10 GB en fp16 y entre 2,5 y 3,5 GB en cuantizacion de 4 bits, aunque estos valores no estan confirmados en la documentacion proporcionada.
- GPU recomendadas: no disponibles en la informacion del adaptador; para el modelo base serian razonables GPUs con al menos 8-16 GB de VRAM.
- Cabe en GPU de consumo: probablemente si en tarjetas de 8 GB o mas con cuantizacion, pero no confirmado para el modelo base ni para el adaptador.
- Opciones de despliegue: PEFT + transformers (carga del adaptador sobre el modelo base); vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| quynzz/threadrop-qwen3.5-4b-sales-r2 | adaptador LoRA sobre 4B | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (modelo base) | 4B | no disponible | no disponible | Hugging Face |
| Adaptadores LoRA de dominio publico comparables | variable | no disponible | variable | no disponible |

No se dispone de informacion suficiente para comparar rendimiento con alternativas de la misma categoria; la comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- La model card esta sin completar: no hay informacion sobre sesgos, datos de entrenamiento ni evaluacion.
- Riesgo de alucinacion inherente al modelo base, agravado por la falta de validacion del ajuste.
- El ajuste esta orientado a un dominio concreto (ventas) y puede degradar el rendimiento general del modelo base.
- Licencia no especificada: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- Idiomas soportados no documentados; no se garantiza un comportamiento correcto en castellano.
- Cero descargas y cero likes: sin evidencia de uso ni validacion por parte de la comunidad.
- El repositorio solo contiene el adaptador; es imprescindible descargar el modelo base, cuyos terminos de licencia tambien deben revisarse.
- No apto para produccion sin una evaluacion propia exhaustiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/quynzz/threadrop-qwen3.5-4b-sales-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper de referencia citado en la card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculador de impacto medioambiental: https://mlco2.github.io/impact
