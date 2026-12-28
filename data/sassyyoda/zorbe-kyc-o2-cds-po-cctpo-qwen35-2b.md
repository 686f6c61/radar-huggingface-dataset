# sassyYoda/zorbe-kyc-o2-cds-po-cctpo-qwen35-2b

## Resumen

`zorbe-kyc-o2-cds-po-cctpo-qwen35-2b` es un ajuste fino (fine-tune) de `Qwen/Qwen3.5-2B` desarrollado por el usuario de Hugging Face `sassyYoda`. Es un modelo multimodal de entrada imagen-texto orientado a la adjudicación de expedientes de alta de clientes (onboarding) en procesos KYC/AML: recibe un paquete de caso sintético y devuelve un checklist de verificación de cinco puntos dentro de etiquetas think seguido de un objeto JSON `KYCDecision` conforme a JSON Schema Draft 2020-12.

El modelo tiene 2.213.241.664 parámetros (~2,2 B) y un repositorio de 4,4 GB en formato safetensors. Su interés radica en que combina un modelo base pequeño y con licencia Apache-2.0 con un pipeline de entrenamiento de tres fases (SFT sobre trazas destiladas de un profesor, más optimización GRPO con recompensas deterministas denominadas CDS-PO y CCTPO) que persigue salidas estructuradas válidas al 100 % y robustez frente a inyección de prompt.

Se distribuye con la librería `transformers`, etiqueta de pipeline `text-generation` y compatibilidad con endpoints OpenAI (vLLM + XGrammar). No registra descargas ni «likes» en el momento de la consulta (0 y 0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal imagen-texto (familia Qwen3.5, tag `qwen3_5`); detalles de capas y atención no disponibles |
| Parametros totales | 2.213.241.664 (~2,2 B), según metadatos del Hub |
| Parametros activos | No aplica (no es MoE, según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; los pesos se publican en `bfloat16` (~4,1 GiB en el checkpoint fusionado) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`) |
| Modelo base | `Qwen/Qwen3.5-2B` |
| Pipeline | text-generation (tags `image-text-to-text`) |
| Tamaño del repositorio | 4,4 GB |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de ~2,2 B de parámetros con soporte de entrada imagen-texto. Sobre esa base se aplica un ajuste fino en tres fases documentadas en la model card bajo la receta `train_v3.1` + `CDS-PO+CCTPO`:

1. **Datos sintéticos (fases 1 y 2):** paquetes de caso KYC generados de forma sintética, con solapamiento nulo de entidades, documentos, nombres y hashes respecto a los conjuntos de evaluación y un `max_5gram_jaccard < 0,35`. Cubren validación de MRZ TD1/TD2/TD3 según ICAO Doc 9303, ruido OCR-B frente a manipulación, normalización de direcciones postales internacionales frente a comprobantes de domicilio caducados o incoherentes, reglas de alias débiles frente a fuertes de listas OFAC, EDD obligatoria para PEP/RCA según FATF Rec 10/12, materialidad de adverse media y escalado ante inyección de prompt.
2. **SFT de arranque en caliente (fase 3):** ajuste supervisado sobre trazas `compact_checklist` verificadas y destiladas de un modelo profesor, consistentes en etiquetas think con un checklist de cinco puntos más el JSON `KYCDecision`.
3. **RLVR con GRPO (fase 4, `o2_cds_po_cctpo`):** optimización GRPO sobre la fase anterior con recompensas deterministas e invariantes de política (CDS-PO + CCTPO) que penalizan errores de decisión, F1 de screening, exactitud de hallazgos por campo, recall de acciones requeridas, fundamentación narrativa y resistencia a inyección de prompt.

No se indica el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó DPO o RLHF clásico; el entrenamiento por refuerzo documentado es GRPO con verificación por reglas, no con modelo de recompensa aprendido. El checkpoint resultante se cita como fusionado en `bfloat16` (~4,1 GiB).

## Capacidades

- Generación de texto con razonamiento estructurado: produce un checklist de verificación de cinco puntos dentro de etiquetas think antes de la decisión final.
- Salida estructurada estricta: objeto `KYCDecision` conforme a JSON Schema Draft 2020-12, pensado para validación con XGrammar en vLLM.
- Adjudicación KYC/AML: decisión final, screening de sanciones y PEP, hallazgos por campo documental y acciones requeridas.
- Procesamiento multimodal imagen-texto (etiqueta `image-text-to-text`), aplicable a documentos de identidad y comprobantes de domicilio.
- Verificación de MRZ TD1/TD2/TD3 según ICAO Doc 9303, distinguiendo ruido de OCR-B frente a manipulación.
- Reglas de screening: alias débiles frente a fuertes (estilo OFAC), PEP/RCA con EDD obligatoria (FATF Rec 10/12) y materialidad de adverse media.
- Robustez ante inyección de prompt con escalado a revisión humana.
- Modo de razonamiento compatible con el parser `qwen3` de vLLM (`--reasoning-parser qwen3`).
- Compatibilidad con la API de chat completions de OpenAI para su despliegue en endpoint.
- Idiomas: únicamente inglés declarado.

## Casos de uso

- **Prototipado de decisión de onboarding en un banco digital:** dado un paquete de caso sintético (documento de identidad, comprobante de domicilio, resultados de screening), el modelo devuelve un `KYCDecision` validable contra JSON Schema, lo que permite construir el flujo completo de decisión con salida tipada y sin postprocesado frágil.
- **Cribado de MRZ en lectura OCR de documentos:** al recibir la imagen o el texto extraído de un documento TD1/TD2/TD3, el modelo distingue errores de OCR-B de manipulaciones reales, útil para triage previo a un sistema de verificación determinista.
- **Evaluación automatizada de expedientes en un centro de operaciones:** con 240-250 casos por suite y exactitud de decisión de 0,783-0,960 según dificultad, sirve como componente de coste y latencia bajos dentro de una tubería de revisión de segundo nivel donde el 4B actúa como modelo principal.
- **Cumplimiento de EDD para PEP/RCA:** el modelo aplica la regla de EDD obligatoria y emite la acción requerida en el JSON, útil en herramientas internas de compliance para generar borradores de expediente que un analista revisa.
- **Detección de inyección de prompt en formularios de cliente:** los casos adversariales del conjunto de datos de entrenamiento reportan un 1.000 de detección (PI Esc) en las tres suites; el modelo puede situarse como filtro de entrada que escala a revisión humana.
- **Investigación con datos sintéticos libres de PII:** al haberse entrenado con datos 100 % sintéticos y licencia Apache-2.0, es utilizable en experimentos académicos sobre verificación estructurada y RLVR sin problemas de privacidad.
- **Generación de grounded narratives:** la métrica de «unsupported claims» (0,004-0,015) lo hace apto para redactar explicaciones de la decisión que luego deben auditarse en revisiones regulatorias, siempre con supervisión humana.
- **Despliegue en entornos con GPU consumer o有限 infraestructura:** con 2,2 B de parámetros y 4,1 GiB en `bfloat16`, cabe en tarjetas de gama media para pruebas internas, lo que facilita integrarlo en pipelines de CI para evaluar regresiones de prompts o esquemas.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la evaluación offline con `compact_checklist`, servido con vLLM y XGrammar (temperatura 0 y `max_tokens=3072`):

| Suite | N | Schema valid | Decision acc | Screening macro-F1 | Field macro acc | Risk exact | Risk ±1 | Actions recall | Unsupported claims | Adv Esc (PI Esc) | Policy invariant |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ID (`eval_cases`) | 250 | 1,000 | 0,960 | 0,970 | 0,988 | 0,900 | 0,984 | 0,952 | 0,004 | 0,960 (1,000) | 0,992 |
| Hard (`eval_hard`) | 240 | 1,000 | 0,783 | 0,847 | 0,968 | 0,829 | 0,908 | 0,879 | 0,015 | 0,721 (1,000) | 0,925 |
| OOD Stress (`ood_stress_dev`) | 250 | 1,000 | 0,924 | 1,000 | 0,982 | 0,932 | 0,940 | 0,970 | 0,006 | 0,900 (1,000) | 0,984 |

No se han publicado comparaciones numéricas frente a modelos externos en la información disponible. La model card remite a un informe de latencia y coste en endpoint (`results/stage6_serving/live_endpoint_report.md`) que no se incluye en el repositorio consultado.

## Requisitos de hardware

- **VRAM en `bfloat16`:** el checkpoint fusionado ocupa ~4,1 GiB, por lo que una inferencia en GPU requiere previsiblemente en torno a 6-8 GiB de VRAM contando caché KV y buffers; los datos exactos de contexto no están disponibles.
- **GPU recomendadas:** no se indican en la ficha del modelo. Por tamaño, un modelo de 2,2 B encaja en GPU de datacenter (A100 40/80 GB, H100) y en GPUs consumer de gama alta (RTX 4090, 3090, A10G), donde cabe ampliamente en `bfloat16` sin cuantización.
- **GPU consumer:** sí cabe con margen en tarjetas con 12-16+ GB de VRAM. No hay datos publicados sobre cuantizaciones GGUF/INT4 ni sobre consumo en tarjetas de 8 GB.
- **Opciones de despliegue:** vLLM ≥ 0,12 con `--reasoning-parser qwen3 --dtype bfloat16 --enable-prefix-caching` y structured outputs con XGrammar (`response_format={"type": "json_schema", ...}`). También `transformers`, y el endpoint OpenAI-compatible descrito (`kyc/serve/modal_vllm.py` sobre Modal). No se documenta soporte de llama.cpp, Ollama ni TGI.
- **Latencia y throughput:** no se han publicado cifras en la información disponible. La model card remite a un informe de benchmarks de latencia y coste en endpoint que no se ha podido consultar; se documenta únicamente que se usó `temperature=0` y `max_tokens=3072`.
- **Ajustes de serving relevantes:** con `KYC_DEFAULT_PROMPT_MODE=compact_checklist`, si el cliente no envía mensaje `system`, el endpoint inyecta la rúbrica canónica de adjudicación; si lo envía, se respeta literalmente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Foco | Disponibilidad |
|---|---|---|---|---|---|
| `sassyYoda/zorbe-kyc-o2-cds-po-cctpo-qwen35-2b` | ~2,2 B | No disponible | Apache-2.0 | Adjudicación KYC/AML con salida JSON estricta | Hugging Face (0 descargas, 0 likes) |
| `Qwen/Qwen3.5-2B` (base) | ~2,2 B | No disponible | Apache-2.0 (según el modelo base) | Modelo generalista imagen-texto | Hugging Face |
| `zorbe-kyc-o2-cds-po-cctpo-4b` (referido en la model card) | ~4 B | No disponible | No disponible | Mismo dominio, recomendado en casos multi-hit duros | Referido pero no verificado |
| Otros fine-tunes de compliance abiertos | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con modelos externos de compliance no está documentada en la información proporcionada. Frente a su modelo base, el modelo añade comportamiento bajo salida estructurada, checklist de razonamiento y adversarialidad; frente al 4B de la misma familia, la propia model card indica que este 2B está pensado como compañero de coste/latencia y que en `eval_hard` el 4B es preferible (la decisión cae a 0,783 en este 2B).

## Limitaciones y advertencias

- **Idioma:** solo inglés; no se ha validado en castellano ni en otros idiomas, pese a la naturaleza regulatoria multijurisdiccional del dominio KYC/AML.
- **Datos 100 % sintéticos:** todas las identidades, documentos MRZ, estados emisores estilo `UTO` y listas son ficticios; el modelo no está entrenado con listas OFAC/PEP reales ni datos documentales reales, por lo que su comportamiento con distribuciones reales puede degradar.
- **Alucinación documentada:** el ratio de «unsupported claims» es bajo (0,004-0,015) pero no nulo; en un entorno regulatorio cualquier afirmación no fundamentada puede ser crítica.
- **Rendimiento en casos duros:** la exactitud de decisión en `eval_hard` es de 0,783 y la escalada frente a inyección de prompt es de 0,721, por lo que no debe usarse como única barrera en esos escenarios.
- **Contexto desconocido:** no se ha publicado la longitud de contexto, lo que impide dimensionar cupos de tokens para expedientes largos.
- **Licencia Apache-2.0:** permite uso comercial siempre que se respete el aviso de licencia, sin obligaciones de compartir mejoras. Aun así, la model card advierte que el cumplimiento KYC/AML en producción requiere supervisión humana y revisión legal por jurisdicción.
- **Estado del repositorio:** creado el 2026-12-27, sin descargas ni «likes» y sin enlaces a paper, demo ni repositorio de código en la model card, lo que refleja disponibilidad experimental.
- **No cuantizado oficialmente:** no hay pesos GGUF/INT4 publicados; cualquier despliegue en GPU con poca VRAM exige cuantizarlo por cuenta propia y volver a validar el JSON schema.
- **Sesgos y alucinación del dominio:** no se han publicado análisis de sesgos; se desconoce el comportamiento con nombres, direcciones o perfiles fuera de la distribución sintética del entrenamiento.
- **Requisitos de entorno:** la model card fija vLLM ≥ 0,12 y XGrammar; versiones antiguas pueden no soportar el parser `qwen3` ni el constrain de esquema.
- **Omisión de mensaje `system` en el endpoint:** puede alterar la rúbrica de evaluación si el cliente no controla el parámetro `KYC_DEFAULT_PROMPT_MODE`, lo que introduce un riesgo de inconsistencia entre entornos de prueba y producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sassyYoda/zorbe-kyc-o2-cds-po-cctpo-qwen35-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio/rama de código referida en la model card (`kyc/serve/modal_vllm.py`): no disponible
- Informe de benchmarks de serving (`results/stage6_serving/live_endpoint_report.md`): no disponible
- Modelo 4B recomendado para casos duros (`zorbe-kyc-o2-cds-po-cctpo-4b`): referencia sin URL, no disponible
- Paper, demo o repositorio adicionales: no disponibles en la información proporcionada
