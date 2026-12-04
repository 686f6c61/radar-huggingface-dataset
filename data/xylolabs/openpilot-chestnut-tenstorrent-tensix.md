# Xylolabs/openpilot-Chestnut-Tenstorrent-Tensix

## Resumen

openpilot Chestnut para Tenstorrent Tensix es un port del modelo de conduccion Chestnut de comma.ai, integrante de la pila openpilot v0.11.2, adaptado para ejecutarse sobre aceleradores Tenstorrent mediante el runtime TT-NN. Lo publica Xylolabs y no es un modelo de lenguaje: es un modelo de percepcion y planificacion de conduccion que consume entradas de camara y produce salidas de control y metadatos de escena para un sistema de asistencia a la conduccion (ADAS).

El repositorio contiene pesos empaquetados en formato bf16x2 (cada matriz almacenada como una tesela BF16 de alta precision mas una tesela residual), codigo fuente del interprete y de los kernels TT-NN, una referencia ONNX en FP32 y casos sinteticos de paridad numerica. Se omite deliberadamente el ONNX original en FP16 y el runtime de openpilot, de modo que este paquete es un artefacto de despliegue y validacion, no un modelo autosuficiente.

Su relevancia es de nicho pero concreta: permite ejecutar el modelo de conduccion de comma.ai sobre hardware Tenstorrent (arquitectura Tensix) en lugar de GPU convencionales, con un objetivo de paridad numerica muy estricto frente a la referencia FP32. El peso total de los pesos es de aproximadamente 1,86 GB y el repositorio ocupa 3,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de conduccion end-to-end (Chestnut, comma.ai); topologia interna no detallada en la informacion disponible |
| Parametros totales | no disponible (pesos empaquetados: 1.856.802.368 bytes en bf16x2) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision y control, no de lenguaje) |
| Tipos de cuantizacion | bf16x2 (BF16 alto + residual BF16); referencia FP32 en ONNX |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | MIT |
| Formato de pesos | pesos empaquetados para TT-NN (ttnn), referencia ONNX FP32 |
| Runtime | TT-NN sobre tt-metal v0.83.0 |
| Tamano del repositorio | 3,5 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la topologia interna del modelo Chestnut original (capas, atencion, cabezas de salida). Lo que si se documenta es el esquema de empaquetado para Tensix: cada peso matricial se almacena como dos teselas BF16, una de alta precision y otra residual, lo que aproxima la precision FP32 con el doble de almacenamiento que un BF16 simple. Este esquema es el que permite alcanzar la paridad numerica reportada frente a la referencia ONNX FP32.

No se proporcionan datos sobre el entrenamiento original de Chestnut (numero de tokens o frames, composicion del dataset, uso de RLHF o ajuste fino). El trabajo de Xylolabs es un port de inferencia, no un reentrenamiento: incluye interprete, kernels y casos de paridad sinteticos, y valida la salida contra el ONNX FP32 con el simulador TT-Sim v1.17.0 sobre tt-metal v0.83.0.

## Capacidades

- Inferencia de conduccion end-to-end: el modelo consume entradas del sistema openpilot y produce las salidas que openpilot v0.11.2 lee desde los metadatos del modelo.
- Salidas de control y planificacion para ADAS, segun el contrato de openpilot (los slices de salida concretos no se detallan en la informacion disponible).
- Ejecucion sobre aceleradores Tenstorrent Tensix mediante TT-NN.
- Validacion de paridad numerica frente a referencia FP32 (PCC, nRMSE y error absoluto maximo por cabeza).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No se documentan capacidades de vision general, audio ni modo de razonamiento.

## Casos de uso

- Despliegue de openpilot sobre hardware Tenstorrent: el paquete permite ejecutar el modelo de conduccion en aceleradores Tensix en lugar de GPU, usando los pesos bf16x2 y los kernels incluidos.
- Validacion de paridad en CI: los casos sinteticos y las metricas por cabeza (PCC minimo 0,999999967562, nRMSE maximo 0,000655936045264, error absoluto maximo 0,0188369750977) permiten comparar una build de TT-NN contra la referencia FP32 de forma automatizada.
- Investigacion en aceleracion de ADAS: sirve como banco de pruebas para medir el comportamiento de kernels TT-NN sobre una red de conduccion real.
- Portabilidad de modelos de comma.ai: el esquema bf16x2 y el interprete documentado en el README de la carpeta bf16x2 pueden reutilizarse como referencia para portar otros modelos de la familia openpilot.
- Evaluacion de precision numerica: la referencia ONNX FP32 incluida permite estudiar el impacto del empaquetado bf16x2 en las salidas del modelo.
- Integracion en pipelines de simulacion: los casos de paridad sinteticos permiten reproducir y depurar discrepancias numericas antes de desplegar en hardware fisico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas en la informacion disponible. La unica metrica reportada es la paridad numerica frente a la referencia FP32 con TT-Sim v1.17.0 y tt-metal v0.83.0:

| Metrica (bf16x2) | Valor |
|---|---|
| PCC minimo | 0,999999967562 |
| nRMSE maximo | 0,000655936045264 |
| Error absoluto maximo | 0,0188369750977 |
| Bytes de pesos | 1.856.802.368 |

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent con arquitectura Tensix; el runtime es TT-NN sobre tt-metal v0.83.0.
- Los pesos bf16x2 ocupan aproximadamente 1,86 GB, por lo que la memoria del acelerador debe acomodar esa cifra mas las activaciones y buffers del interprete.
- No se documenta compatibilidad con GPU de consumo (RTX 4090 y similares), A100 ni H100: el artefacto esta pensado para Tensix.
- Opciones de despliegue: TT-NN con tt-metal v0.83.0; el simulador TT-Sim v1.17.0 permite ejecutar los casos de paridad sin hardware fisico.
- No se publican datos de latencia ni throughput.
- La descarga se realiza con `hf download Xylolabs/openpilot-Chestnut-Tenstorrent-Tensix --include "bf16x2/*" --local-dir openpilot-Chestnut-Tenstorrent-Tensix`.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|
| openpilot Chestnut (Tensix, este repo) | Modelo de conduccion, port TT-NN | Pesos bf16x2 + ONNX FP32 de referencia | MIT | Tenstorrent Tensix |
| Chestnut original (comma.ai) | Modelo de conduccion | ONNX FP16 | MIT (segun el repo de origen) | Runtime openpilot |
| Otros modelos de la familia openpilot | Modelos de conduccion | ONNX | MIT (segun el repo de origen) | Runtime openpilot |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no admite prompts; cualquier uso fuera de la conduccion asistida carece de soporte.
- El paquete omite el ONNX original en FP16 y el runtime de openpilot, por lo que no es ejecutable de forma autonoma sin el resto de la pila.
- La validacion se ha hecho con el simulador TT-Sim v1.17.0, no necesariamente en silicio Tensix; el comportamiento en hardware real puede diferir.
- El error absoluto maximo reportado (0,0188369750977) implica que las salidas no son identicas a la referencia FP32.
- Modelo de conduccion: cualquier uso en un vehiculo real conlleva riesgos de seguridad y requiere las salvaguardas de openpilot; no debe tratarse como sistema autonomo certificado.
- No se documentan sesgos, cobertura geografica ni condiciones de iluminacion o climatologia soportadas.
- Licencia MIT, que permite uso comercial, pero los creditos de comma.ai (Copyright 2018, Comma.ai, Inc.) y de Xylolabs (interprete y kernels, Copyright 2026) deben conservarse.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-Chestnut-Tenstorrent-Tensix
- Guia de formato y ejecucion: https://huggingface.co/Xylolabs/openpilot-Chestnut-Tenstorrent-Tensix/blob/main/bf16x2/README.md
- Documento de desarrollo: https://huggingface.co/Xylolabs/openpilot-Chestnut-Tenstorrent-Tensix/blob/main/DEVELOPMENT.md
- Chestnut FP16 ONNX original (comma.ai): https://huggingface.co/commaai/openpilot_driving_models/blob/ea306f534159ac9a3caab0ac3bd4a5f82f9cd805/8d736683-fed4-4e48-96fd-eae5d9d5bc56/12864/big_driving_supercombo.onnx
- openpilot v0.11.2: https://github.com/commaai/openpilot/tree/6939d172e85e3b91f16d90cc8de72e8f938cc196
