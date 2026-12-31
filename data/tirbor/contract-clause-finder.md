# tirbor/contract-clause-finder

## Resumen

`tirbor/contract-clause-finder` es un ajuste fino (SFT) de Qwen2.5-1.5B-Instruct orientado a una tarea muy concreta: localizar y citar textualmente pasajes de contratos que corresponden a 41 tipos de clausulas. Lo publica el usuario tirbor en Hugging Face y se distribuye como cuantizacion Q4_K_M en formato GGUF (0,9 GiB de pesos), pensado para ejecutarse en CPU junto a una pequena pagina que lee el contrato y muestra las citas.

El modelo resuelve el problema de la extraccion de clausulas sin necesidad de infraestructura de GPU: recibe una instruccion, hasta 2048 tokens de contrato, el nombre de un tipo de clausula y su definicion, y devuelve una lista JSON de citas literales o `[]`. Ademas, el repositorio incluye un `bundle.json` con definiciones de clausulas, tres contratos de ejemplo y un modelo de confianza (`abstain`) que convierte las probabilidades de los tokens en una probabilidad de acierto para descartar citas dudosas.

Su relevancia es acotada pero practica: demuestra un flujo completo de ajuste fino sobre un modelo base pequeno (1.543.714.304 parametros) con datos de CUAD v1, cuantizacion con llama.cpp y un mecanismo de abandono calibrado, todo bajo licencia Apache 2.0 y con 1,0 GB de tamano de repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct, ajustado con SFT) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No especificada en la model card; el prompt admite hasta 2048 tokens de contrato mas instruccion, nombre y definicion de clausula |
| Tipos de cuantizacion | Q4_K_M (GGUF, 4 bits por peso, 0,9 GiB); existe tambien la version sin cuantizar `contracts_sft` a 16 bits (2,9 GiB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`*.gguf`) y `bundle.json` con checksum, definiciones de clausulas, contratos de ejemplo y umbral de `abstain` |

## Arquitectura y entrenamiento

La base es Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.543.714.304 parametros, sobre el que se aplico un ajuste supervisado (SFT) especifico de extraccion de clausulas. El autor indica que el modelo fue entrenado unicamente en el formato de prompt descrito (instruccion + hasta 2048 tokens de contrato + nombre y definicion de tipo de clausula) y que no se probaron otros formatos de prompt.

Los datos provienen de CUAD v1 (The Atticus Project), bajo CC BY 4.0, junto con las definiciones de clausulas y los contratos de ejemplo incluidos en el repositorio. La cuantizacion a Q4_K_M se realizo con llama.cpp. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; el autor tampoco documenta innovaciones de decodificacion especulativa ni mecanismos de atencion lineal.

El componente diferencial es el calibrado de confianza: el archivo `bundle.json` incluye, bajo la clave `abstain`, un modelo de confianza y un umbral que traduce las probabilidades de los tokens de la respuesta en una probabilidad de acierto, de modo que la pagina descarta las citas por debajo del umbral. El umbral se ajusta por empresa usando contratos de otras empresas, evitando fuga de datos.

## Capacidades

- Extraccion de citas literales de clausulas contractuales para 41 tipos de clausula definidos en el bundle.
- Generacion de texto en formato JSON estricto: lista de citas exactas o `[]`.
- Procesamiento de hasta 2048 tokens de contrato por consulta, una consulta cada vez.
- Salida compatible con endpoints (tag `endpoints_compatible`) y uso conversacional declarado en metadatos.
- Estimacion de confianza por cita mediante probabilidades de tokens y umbral `abstain` (operacion implementada en la pagina que acompana al modelo, no como capacidad autonoma del modelo).
- Ejecucion en CPU con el archivo GGUF Q4_K_M de 0,9 GiB.
- Capacidad multilingue: limitada a ingles; no hay soporte documentado para espanol ni otros idiomas.
- Soporte de tool calling, function calling, agentes, vision o audio: no disponible.

## Casos de uso

- Revision preliminar de contratos en despachos pequenos: lanzar una consulta por cada uno de los 41 tipos de clausula sobre contratos de hasta 2048 tokens, obteniendo citas literales trazables que el revisor humano valida despues.
- Clasificacion automatica de expedientes: procesar lotes de contratos en CPU (sin GPU) y almacenar las citas devueltas por tipo de clausula como campos estructurados para indexar y filtrar documentos.
- Alerta de clausulas ausentes en flujos de onboarding: ejecutar el modelo sobre plantillas propias y registrar los tipos de clausula que devuelven `[]`, usando el umbral `abstain` para separar ausencias confiables de casos dudosos.
- Extraccion de clausulas en entornos sin GPU: el GGUF Q4_K_M de 0,9 GiB cabe en cualquier portatil y permite ejecutar la pagina de demostracion en local, util para prototipado o entornos con restricciones de confidencialidad.
- Investigacion sobre cuantizacion y calibracion: el repositorio ofrece una comparativa cuantificada (16 bits frente a 4 bits) con intervalos de confianza al 95% re-muestreando empresas, util para estudiar el efecto de la cuantizacion en tareas de extraccion estructurada.
- Generacion de conjuntos de datos etiquetados: usar las citas con confianza alta como pre-etiquetado para construir o ampliar corpus de clausulas, revisando manualmente solo las respuestas con probabilidad baja.
- Integracion en pipelines de gestion documental: el formato JSON de salida y el tamano reducido permiten encadenar el modelo con validadores sintacticos y bases de datos documentales sin infraestructura adicional.

## Benchmarks y rendimiento

El autor publica puntuaciones de **validacion** (no de test), con intervalos al 95% obtenidos re-muestreando empresas y con un umbral especifico por modelo. La tabla siguiente reproduce los datos de la model card:

| Modelo | Bits por peso | GiB de pesos | F1 | F1 con umbral | Recall (clausula presente) | Recall con umbral | Exactitud (clausula ausente) | Exactitud con umbral |
|---|---|---|---|---|---|---|---|---|
| contracts_sft | 16 | 2,9 | 0,550 | 0,579 | 0,623 | 0,533 | 0,808 | 0,899 |
| contracts_sft_q4_k_m | 4 | 0,9 | 0,524 | 0,553 | 0,637 | 0,524 | 0,772 | 0,889 |
| Diferencia | | | -0,026 (-0,042 a -0,005) | -0,026 (-0,041 a -0,012) | 0,015 (-0,004 a 0,036) | -0,009 (-0,029 a 0,010) | -0,037 (-0,047 a -0,027) | -0,010 (-0,020 a 0,000) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: 0,9 GiB de pesos con Q4_K_M (mas overhead de contexto y KV cache); 2,9 GiB si se usa la version de 16 bits `contracts_sft`.
- GPU recomendadas: no documentadas; el diseno apunta a ejecucion en CPU, por lo que cabe en cualquier GPU consumer (RTX 4090, RTX 3060, integradas con suficiente memoria) sin requisitos especiales.
- Cabe en consumer GPU: si, con holgura; tambien en CPU y portatiles.
- Opciones de despliegue: llama.cpp (formato GGUF, cuantizacion hecha con llama.cpp), y en general cualquier runtime compatible con GGUF como Ollama o llama-cpp-python; la model card menciona una pagina que descarga `*.gguf` y `bundle.json` por URL, asi como la etiqueta `endpoints_compatible`. No se mencionan vLLM ni TGI para el formato GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tirbor/contract-clause-finder | 1.543.714.304 | No especificada; admite 2048 tokens de contrato en el prompt | Extraccion de citas para 41 tipos de clausula | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B aprox. | No disponible en la informacion proporcionada | Generacion de texto y conversacion general | Apache 2.0 | Hugging Face |
| contracts_sft (version 16 bits del mismo autor) | 1.543.714.304 | Igual que la version cuantizada | Extraccion de clausulas | Apache 2.0 | Incluida en la misma model card; no se indica repositorio separado |
| Modelos especializados en CUAD de terceros | no disponible | no disponible | Extraccion de clausulas | no disponible | no disponible |

## Limitaciones y advertencias

- No es asesoramiento legal: el autor lo declara explicitamente. El modelo omite clausulas y cita pasajes incorrectos.
- Un `[]` no significa que el contrato carezca de esa clausula; la exactitud para clausulas ausentes es de 0,772 sin umbral y 0,889 con umbral en la version Q4_K_M.
- El F1 de validacion esta entre 0,524 y 0,579 segun el umbral, lo que exige revision humana en cualquier uso real.
- Entrenado y evaluado solo con contratos en ingles de un unico dataset publico (CUAD v1), que un modelo preentrenado podria haber visto antes: riesgo de contaminacion.
- No se probaron formatos de prompt distintos al descrito; las respuestas fuera de ese formato no estan validadas.
- La cuantizacion Q4_K_M reduce la exactitud (entre -0,026 y -0,037 en F1 y exactitud sin umbral, segun los intervalos reportados).
- Los umbrales de `abstain` se ajustan por empresa con contratos de otras empresas, por lo que requieren recalibrado para nuevos dominios.
- Sin soporte documentado de espanol ni de otros idiomas.
- Licencia Apache 2.0 para los pesos; los datos de entrenamiento y las definiciones de clausulas son de CUAD v1 bajo CC BY 4.0, lo que implica condiciones de atribucion si se redistribuyen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tirbor/contract-clause-finder
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 4.0 (datos CUAD v1): https://creativecommons.org/licenses/by/4.0/
- Dataset CUAD v1 (The Atticus Project): https://www.atticusprojectai.org/cuad
