# TheBoringDept/privacy-engine-mini

## Resumen

`privacy-engine-mini` es un modelo compacto de deteccion y redaccion de informacion personal identificable (PII) desarrollado por TheBoringDept. Se trata de un encoder tipo ELECTRA (`google/electra-small-discriminator`) de 13,5 millones de parametros, afinado para etiquetado de tokens en formato BIO con 71 etiquetas y exportado a ONNX en cuantizacion INT8 (`dynamic_matmul_gather`). Su peso total en disco es de aproximadamente 14,3 MB, lo que lo situa en la categoria de modelos para dispositivos perifericos, portatiles y contenedores pequenos.

El modelo resuelve un problema concreto: detectar entidades sensibles (nombres, correos, organizaciones, identificadores) en texto en ingles y redactarlas antes de que salgan de un entorno controlado, sin depender de GPU ni de PyTorch en tiempo de inferencia. Su relevancia actual radica en que ofrece un equilibrio poco habitual entre huella de memoria (131,9 MB de RSS en la CLI de Rust), latencia (16,19 ms p50 por documento a un hilo) y tasa de falsos positivos muy baja sobre documentacion tecnica limpia (0,0012 de tasa de caracteres).

El modelo forma parte de una familia con tres niveles (`mini`, `base`, `pro`) y conserva el alias heredado `base-electra-v3-i8`. La licencia es Apache-2.0 y el unico idioma soportado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ELECTRA (discriminador), uncased |
| Parametros totales | 13.501.255 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`dynamic_matmul_gather`), exportacion ONNX |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`detector.onnx`, 14,29 MB) + `tokenizer.json` (0,71 MB) + `model.json` |
| Libreria | onnx |
| Etiquetado | BIO con 71 etiquetas |
| Tamano del repo | 0,0 GB (aproximadamente 15 MB en artefactos) |

## Arquitectura y entrenamiento

El modelo parte de `google/electra-small-discriminator` y se entrena mediante ajuste fino continuado desde un checkpoint previo `base-electra-v2-fp32`, durante 2 epocas, con congelacion de las 5 primeras capas (`--freeze-layers 5`), precision `bf16` y ponderaciones de perdida ajustadas (`outside_weight=0.87`, `critical_boost=1.25`, `org_boost=1.35`). La salida es una clasificacion de tokens en 71 etiquetas BIO orientada a deteccion de entidades y redaccion.

El conjunto de datos de entrenamiento consta de 15.100 ejemplos de entrenamiento, 1.150 de desarrollo y 1.150 de calibracion, procedentes de corpus permisivos de PII multidominio (`OpenPII`, `Nemotron-PII`, `Gretel-EN`, `kiji`/`urchade`/`privy` de Gravitee, `Tamarillo`, `PII-TRACE`), mas 2.500 textos reales sin PII filtrados, 1.200 negativos duros operacionales y 1.200 negativos sinteticos limpios. Se excluyeron los resumenes de los paneles A-H y se aplico deduplicacion MinHash LSH con umbral 0,75 (91 descartes). La verificacion de paridad entre PyTorch y ONNX FP32 da una diferencia maxima de 3,6e-5; la puerta de calidad INT8 pasa con `span=0.9395`, `clean=0.9788` y `f1=0.9551` en calibracion, con `temperature=0.85` y `threshold=0.35`.

## Capacidades

- Deteccion de PII en texto en ingles mediante etiquetado de tokens BIO con 71 etiquetas.
- Redaccion automatica de entidades detectadas (el metodo `protect()` devuelve un resultado con `require()` y sesion cerrable).
- Inferencia en CPU sin dependencia de PyTorch: solo ONNX Runtime y `tokenizer.json`.
- Ejecucion en dos runtimes: Python (RSS pico de 187,0 MB) y CLI en Rust (RSS pico de 131,9 MB).
- Rendimiento en CPU de un hilo: 20,0 ms p50 en Python y 16,19 ms p50 en Rust, con 147,2 documentos por segundo en 4 nucleos.
- Alta especificidad sobre texto tecnico limpio: 97,3 % de documentos intactos en el panel H (300 documentos no vistos de RFC, Flask, scikit-learn y libreria estandar de Python), con tasa de falsos positivos de 0,0012 por caracter.
- No dispone de soporte de tool calling, agentes, vision, audio ni modo de razonamiento; es un modelo discriminativo de etiquetado, no generativo.

## Casos de uso

- Redaccion previa al envio a APIs de terceros: el modelo se ejecuta en el mismo host que el cliente y elimina correos, nombres e identificadores antes de que el prompt salga hacia un proveedor externo, con 16-20 ms por documento y sin GPU.
- Enmascarado de logs de aplicacion: integrado como paso previo al envio de logs a un colector central, aprovecha la baja tasa de falsos positivos (0,0012 por caracter en documentacion tecnica) para no degradar la legibilidad de trazas utiles.
- Cumplimiento en portatiles de empleados: con 131,9 MB de RSS en la CLI de Rust cabe en cualquier portatil sin GPU y permite redactar documentos locales antes de sincronizarlos con la nube.
- Sanitizacion de conjuntos de datos para entrenamiento: el modelo puede procesar lotes de documentos en un contenedor pequeno (14,3 MB de artefactos) para retirar PII antes de construir datasets de ajuste fino.
- Filtro en pipelines de atencion al cliente: al procesar tickets en ingles, marca entidades sensibles en el texto antes de almacenarlo o de reenviarlo a un sistema de ticketing, con un coste de CPU de un solo hilo.
- Verificacion en entornos de borde: en dispositivos con memoria limitada, la inferencia ONNX INT8 sin PyTorch permite ejecutar deteccion de PII dentro de un contenedor minimo o en un servicio embebido.
- Auditoria de documentacion tecnica: el panel H (RFC, Flask, scikit-learn, stdlib) demuestra que el modelo deja intacto el 97,3 % de los documentos, lo que lo hace apto para escanear repositorios de documentacion sin generar ruido masivo.

## Benchmarks y rendimiento

Resultados sobre 2.585 documentos en ingles retenidos (8 paneles, A-H):

| Runtime | A (p50) | B | D | E | F | C Cln | G Cln (FP) | H Cln (FP) | mSpan | mCrit | mCln |
|---|---:|---:|---:|---:|---:|---:|---|---|---:|---:|---:|
| Python (1 hilo) | 0,970 (20,0 ms) | 0,905 | 0,949 | 0,986 | 0,989 | 1,000 | 0,821 (0,0092) | 0,973 (0,0012) | 0,9596 | 0,9781 | 0,9315 |
| Rust CLI (1 hilo) | 0,977 (16,19 ms) | 0,911 | 0,949 | 0,986 | 0,986 | 1,000 | 0,821 | 0,973 | 0,9618 | 0,9760 | 0,9315 |

Comparacion en el panel H (300 documentos no vistos de RFC, Flask, scikit-learn y stdlib de Python), porcentaje de documentos intactos:

| Modelo | Documentos intactos | Latencia |
|---|---:|---:|
| `privacy-engine-mini` (14,3 MB) | 97,3 % (FP 0,0012) | no disponible en panel H |
| `OpenMed-Base-184M` | 97,0 % | 391,9 ms |
| `Gravitee` | 94,0 % | no disponible |
| `OpenMed-Small-44M` | 90,0 % | no disponible |
| `Presidio` | 47,0 % | no disponible |

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia es exclusivamente CPU con ONNX Runtime INT8.
- Memoria RAM: 187,0 MB de RSS pico en Python y 131,9 MB en la CLI de Rust.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU.
- Cabe en cualquier portatil o contenedor pequeno, incluidos entornos sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime en Python (paquete `privacy_engine`) o CLI en Rust; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un encoder discriminativo ONNX.
- Latencia y throughput: 20,0 ms p50 (Python, 1 hilo), 16,19 ms p50 (Rust, 1 hilo), 147,2 documentos por segundo en 4 nucleos.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Enfoque | Documentos intactos (panel H) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `privacy-engine-mini` | 13,5 M / 14,3 MB | ELECTRA + ONNX INT8, CPU | 97,3 % (FP 0,0012) | Apache-2.0 | Hugging Face |
| `OpenMed-Base-184M` | 184 M | Deteccion de PII | 97,0 % (391,9 ms) | no disponible | no disponible |
| `OpenMed-Small-44M` | 44 M | Deteccion de PII | 90,0 % | no disponible | no disponible |
| `Gravitee` | no disponible | Deteccion de PII | 94,0 % | no disponible | no disponible |
| `Presidio` | no disponible | Reglas + NER | 47,0 % | no disponible | no disponible |

El modelo se posiciona como la opcion mas ligera de la comparativa, con una tasa de documentos intactos superior a la de `OpenMed-Base-184M` (que tiene 13 veces mas parametros) y muy por encima de `Presidio`.

## Limitaciones y advertencias

- Solo soporta ingles; no hay cobertura de otros idiomas.
- Es text-only: no procesa imagenes, audio ni documentos escaneados.
- El vocabulario es uncased, lo que sacrifica senales de mayusculas en organizaciones no vistas respecto a los modelos `base` y `pro` de la misma familia.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos negativos y falsos positivos en la deteccion de entidades; los paneles G y H reportan tasas de FP de 0,0092 y 0,0012 por caracter respectivamente.
- La longitud de contexto no esta documentada en la informacion disponible, lo que limita planificar el troceado de documentos largos.
- No es una certificacion regulatoria, ni una garantia universal de seguridad, ni ofrece garantia de privacidad diferencial.
- El uso comercial esta permitido por la licencia Apache-2.0, pero el usuario debe verificar las licencias de los corpus de entrenamiento subyacentes si redistribuye derivados.
- La model card indica que solo se usaron corpus permisivos (sin conjuntos `CC BY-NC` ni `ND`).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/TheBoringDept/privacy-engine-mini
- Modelo base del encoder: `google/electra-small-discriminator` (referenciado en la model card, sin URL explicita en la informacion proporcionada)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
