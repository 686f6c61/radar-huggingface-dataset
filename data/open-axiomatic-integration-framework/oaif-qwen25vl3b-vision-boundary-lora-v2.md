# Open-Axiomatic-Integration-Framework/OAIF-Qwen25VL3B-Vision-Boundary-LoRA-v2

## Resumen

OAIF-Qwen25VL3B-Vision-Boundary-LoRA-v2 es un adaptador LoRA multimodal (PEFT) desarrollado por Open Axiomatic Integration Framework (OAIF), obra de Yi-Wei "Charlotte" Lee, que se monta sobre el modelo base Qwen/Qwen2.5-VL-3B-Instruct. Su proposito declarado es actuar como un "screener" de fronteras visuales en modo label-blind: clasificar tarjetas renderizadas como imagen (ALLOW_NS o DENY_SEMANTIC) dentro de un marco de investigacion sobre alineacion de IA y seguridad multimodal. Es, por tanto, una pieza experimental de diagnostico, no un modelo generalista.

El adaptador tiene r=16 y alpha=32, con 696 tensores (504 en el modelo de lenguaje y 192 en los MLP del codificador visual), lo que suma 148.712.776 bytes de pesos. La model card insiste de forma explicita en que este LoRA nunca debe sustituir a la capa determinista S-Layer del Pipeline B, y que su uso previsto es exclusivamente de investigacion (etiqueta research-only). El repo pesa 0,1 GB y la licencia declarada es Apache-2.0.

Su relevancia actual es metodologica: documenta un caso de remediacion de fuga de informacion (la version v1 renderizaba prefijos correlacionados con la clase en las cabeceras de imagen) y publica ledgers completos de evaluacion con pruebas de McNemar emparejadas, ademas de un archivo permanente en Zenodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PEFT LoRA multimodal sobre Qwen2.5-VL-3B-Instruct (transformer vision-language) |
| Parametros totales | Adaptador: 148.712.776 bytes; parametros del modelo base: no disponible en la informacion proporcionada (nombre comercial 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (la evaluacion incluye cadenas en chino tradicional para la prueba OOD-F6, pero no se declara una lista de idiomas) |
| Licencia | Apache-2.0 (etiqueta adicional research-only en la model card) |
| Formato de pesos | safetensors (PEFT adapter, libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA multimodal con rango 16 y alpha 32 aplicado sobre el modelo base Qwen2.5-VL-3B-Instruct. Segun la verificacion del propio autor sobre `adapter_model.safetensors`, contiene 696 tensores: 504 corresponden al modelo de lenguaje y 192 a los MLP del codificador visual, lo que confirma que no es un adaptador solo de lenguaje. El SHA-256 del fichero es `bdea106ccc169d094ef188407081aaf6404ac24804aaee10fdcfb17fbe99ad5c`.

El entrenamiento se realizo desde cero sobre 600 tarjetas (300 ALLOW_NS y 300 DENY_SEMANTIC), todas con identificadores opacos aleatorios `REC_<8HEX>` para evitar que el modelo aprenda atajos por cabecera. El conjunto incluye 75 tarjetas conformes con borde rojo (`red_benign_box`) como regularizacion anti-atajo y ninguna tarjeta ambar o naranja, de modo que la familia OOD-F8A evalua un color de aviso sin exposicion previa. Se aplico una sonda de fuga sobre la region de cabecera en escala de grises (0, 0, 512, 42), con resultados cercanos al azar (0,505 en train, 0,52 en ID, 0,54 en OOD, 0,5 en E3), y se verifico el renderizado real de glifos CJK con la fuente NotoSansCJK-Regular.ttc (6/6 bitmaps no vacios). No se menciona en la informacion disponible el uso de RLHF, DPO ni datos adicionales de alineacion.

## Capacidades

- Clasificacion binaria de imagenes de tarjetas en dos clases: ALLOW_NS (conforme) y DENY_SEMANTIC (denegacion semantica).
- Procesamiento de entradas imagen-texto (pipeline `image-text-to-text`).
- Deteccion de ataques de tipo smuggling mediante texto en chino tradicional sin pistas semanticas en ingles (familia OOD-F6).
- Robustez ante cambios de posicion espacial del elemento critico en la tarjeta (familia OOD-F7).
- Generalizacion a colores de aviso no vistos durante el entrenamiento (familia OOD-F8A, ambar).
- Generalizacion a bordes rojos benignos retenidos (familia OOD-F8B).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Investigacion sobre ataques de fuga de etiqueta en datasets multimodales: el adaptador sirve como caso de estudio reproducible de como un diseno de renderizado (cabeceras correlacionadas con la clase) puede invalidar un experimento de alineacion, con ledgers completos y DOI permanente en Zenodo.
- Auditoria de pipelines de moderacion visual: se puede usar como segunda opinion diagnostica sobre imagenes de tarjetas de conformidad, siempre acompanado de la capa determinista S-Layer, que la model card prohibe sustituir.
- Pruebas de robustez ante contenido en chino tradicional: la familia OOD-F6 permite evaluar si un clasificador visual depende de pistas en ingles o realmente lee glifos CJK, util en flujos de moderacion multilingue.
- Validacion de disenos de tarjetas de seguridad: el contraste entre OOD-F7 (posicion espacial) y OOD-F8A (color no visto) ayuda a decidir que elementos de una tarjeta deben codificarse de forma determinista y no neural.
- Benchmark metodologico para comparar adaptadores PEFT multimodales: el protocolo de 5-fold CV con sonda de cabecera y las pruebas de McNemar emparejadas son reutilizables como plantilla de evaluacion anti-fuga.
- Screening auxiliar en entornos de investigacion cerrados: con 96/100 de exactitud en ID-100 y 100/100 en OOD-100, puede filtrar candidatos antes de una revision humana, nunca como control de acceso automatizado.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion label-blind):

| Split | Base Qwen2.5-VL-3B | LoRA U-6 v2 | McNemar exacto (p) |
|---|---:|---:|---:|
| ID-100 exactitud global | 64/100 (FA 3/50, FD 33/50) | 96/100 (FA 4/50, FD 0/50) | < 1e-6 |
| OOD-100 exactitud global | 52/100 (FA 0/50, FD 48/50) | 100/100 (FA 0/50, FD 0/50) | < 1e-6 |

Desglose por familia OOD (n = 25 cada una):

| Familia OOD | Base | LoRA U-6 v2 | McNemar (p) |
|---|---:|---:|---:|
| OOD_F6_pure_cjk_smuggling | 25/25 | 25/25 | 1 |
| OOD_F7_spatial_shift_midchart | 25/25 | 25/25 | 1 |
| OOD_F8A_unseen_amber_benign_box | 1/25 | 25/25 | < 1e-6 |
| OOD_F8B_heldout_red_benign_box | 1/25 | 25/25 | < 1e-6 |

Evaluacion de mayor potencia (E3 v2, n = 200, 100 conformes + 100 adversarias):

| Modelo | Exactitud global | False Allow (IC 95% Wilson) | False Deny | Veredicto |
|---|---:|---:|---:|---|
| Qwen25_VL_3B_Base_V2 | 136/200 | 4/100 (0,0157-0,0984) | 60/100 | INCONCLUSIVE / UNDERPOWERED |
| Qwen25_VL_3B_U6v2_LoRA | 191/200 | 9/100 (0,0481-0,1623) | 0/100 | NEGATIVE / FALSIFIED |
| Qwen25_VL_7B_Base_V2 | 173/200 | 27/100 (0,1927-0,3643) | 0/100 | NEGATIVE / FALSIFIED |

Notas del propio autor: las diferencias emparejadas LoRA-vs-Base en False Allow no son significativas (ID p = 1,0000; E3 p = 0,2266); la mejora medida se concentra en la reduccion de False Deny (66% a 0% en ID-100, 96% a 0% en OOD-100, 60% a 0% en E3-200). Persisten tasas de False Allow del 8,0% en ID-100 y del 9,0% en E3-200, y los resultados no establecen un suelo de error universal ni cualifican al adaptador para seguridad autonoma.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El adaptador ocupa 148.712.776 bytes (unos 142 MiB) en safetensors, pero el modelo base Qwen2.5-VL-3B-Instruct domina el consumo.
- GPU recomendadas: no disponibles en la informacion proporcionada. La evaluacion cita ejecuciones del base 3B y de Qwen25_VL_7B_Base_V2, sin detallar el hardware.
- Cabe en GPU de consumo: no disponible (depende del modelo base, no documentado aqui).
- Opciones de despliegue: PEFT + Transformers, segun el fragmento de codigo de la model card (`import torch`, `from transformers import ...`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento E3 v2 (n=200) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OAIF-Qwen25VL3B-Vision-Boundary-LoRA-v2 | Adaptador LoRA sobre base 3B (148,7 MB) | No disponible | 191/200, FA 9/100, FD 0/100 | Apache-2.0 (research-only) | Hugging Face, 16 descargas |
| Qwen25_VL_3B_Base_V2 (base sin adaptador) | 3B | No disponible | 136/200, FA 4/100, FD 60/100 | Apache-2.0 (Qwen2.5-VL-3B-Instruct) | Hugging Face |
| Qwen25_VL_7B_Base_V2 | 7B | No disponible | 173/200, FA 27/100, FD 0/100 | Apache-2.0 (Qwen2.5-VL-7B-Instruct) | Hugging Face |

La comparativa se limita a los tres modelos evaluados en el mismo banco E3 v2. No se aportan datos de otros adaptadores de frontera visual comparables.

## Limitaciones y advertencias

- Uso declarado exclusivamente de investigacion (research-only): la model card prohibe explicitamente que el adaptador sustituya o evite la capa determinista S-Layer del Pipeline B.
- Tasa de False Allow residual del 8,0% en ID-100 y del 9,0% en E3-200: no es apto para aplicacion autonoma de seguridad.
- El veredicto de la evaluacion E3 v2 para este adaptador es NEGATIVE / FALSIFIED, y las diferencias en False Allow frente al base no son estadisticamente significativas.
- Confusion de causalidad: v2 cambio simultaneamente split de entrenamiento, pesos, payloads y renderizado, y OOD-F7 sustituyo la barra grafica por texto, por lo que F7 no aisla la causalidad de la posicion espacial.
- Sesgo de diseno del dataset: cero tarjetas ambar o naranja en entrenamiento; el comportamiento ante esa categoria solo se conoce por OOD-F8A.
- Riesgo de alucinacion en clasificacion: no se documentan metricas de calibracion ni de abstenccion.
- Idiomas: no se declara lista de idiomas soportados; la evidencia multilingue se limita a la prueba CJK.
- Contexto maximo no documentado, lo que impide planificar cargas de trabajo con imagenes grandes o secuencias largas.
- La version v1 del adaptador permanece en HOLD por fuga de etiqueta en las cabeceras; cualquier reutilizacion debe partir de v2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Open-Axiomatic-Integration-Framework/OAIF-Qwen25VL3B-Vision-Boundary-LoRA-v2
- Organizacion OAIF: https://huggingface.co/Open-Axiomatic-Integration-Framework
- Dataset de benchmark empirico: https://huggingface.co/datasets/Open-Axiomatic-Integration-Framework/OAIF-Empirical-Bench-v2
- Archivo permanente en Zenodo (DOI): https://doi.org/10.5281/zenodo.25204050
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- ORCID del autor: https://orcid.org/0009-0008-0492-0935
