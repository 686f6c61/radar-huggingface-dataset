# ridloabelian/ziswaf-account-classifier-onnx

## Resumen

El modelo `ziswaf-account-classifier-onnx` es un clasificador de texto en indonesio desarrollado por el usuario ridloabelian, diseñado para categorizar memorandos de transacciones de finanzas sociales islámicas (ZISWAF: zakat, infak, sedekah y wakaf) en ocho clases contables conforme a los estándares PSAK 412 y PSAK 109. Su propósito es automatizar el enrutamiento contable en un ERP Sharia basado en Odoo 18/19, sugiriendo asientos de diario y códigos del plan contable (CoA) a partir de la descripción de una operación.

No es un modelo de lenguaje generativo ni una red neuronal profunda: se trata de un clasificador lineal determinista compuesto por una vectorización TF-IDF (n-gramas de palabras y caracteres) seguida de una regresión logística multinomial. Con solo 2.312 parámetros totales y un artefacto ONNX de 10.763 bytes, está pensado para ejecución en CPU, en el borde o incluso en navegador mediante ONNX Runtime, con una latencia declarada de 0,01 ms por muestra.

Su relevancia es de nicho pero muy concreta: ofrece una taxonomía contable explícita y trazable (etiqueta, estándar, cuentas de debe y haber recomendadas) para entidades de gestión de wakaf y zakat en Indonesia, con una precisión reportada de 0,925 sobre un conjunto de evaluación de 80 memorandos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF (n-gramas de palabra (1,2) y char_wb (4), 256 características, sublinear) + regresión logística multinomial L2 |
| Parametros totales | 2.312 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificador de texto corto, sin ventana definida) |
| Tipos de cuantizacion | no disponible (pesos float32) |
| Idiomas soportados | indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, 10.763 bytes) y Safetensors (`model.safetensors`, 9.448 bytes) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline clásico de procesamiento de lenguaje natural: vectorización TF-IDF con n-gramas de palabras de orden (1,2) y n-gramas de caracteres `char_wb` de tamaño 4, limitada a 256 características con ponderación sublinear, seguida de una regresión logística multinomial normalizada en L2. Los pesos se exportan como tensor de entrada float32, con matrices de pesos [8, F], sesgo [8] e IDF [F]. No emplea transformers, atención ni capas profundas; es un modelo determinista y altamente interpretable.

El entrenamiento se realizó sobre el dataset `ridloabelian/indonesian-ziswaf-standards`, con 240 memorandos de entrenamiento y 80 de evaluación con solapamiento de frases estrictamente nulo. No se documenta el uso de RLHF, DPO ni ajuste por preferencias, algo coherente con la naturaleza del modelo. La paridad numérica entre la salida ONNX y la implementación NumPy con Safetensors presenta una diferencia máxima de probabilidad de 1,94e-07, lo que garantiza consistencia entre ambos formatos.

## Capacidades

- Clasificación de memorandos contables en ocho categorías: `wakaf_permanen`, `wakaf_temporer`, `hasil_pengelolaan_wakaf`, `penyaluran_mauquf_alaih`, `penerimaan_zakat`, `penyaluran_asnaf_zakat`, `infak_sedekah_terikat` e `infak_sedekah_tidak_terikat`.
- Enrutamiento a códigos del plan contable (CoA) conforme a PSAK 412 y PSAK 109, incluyendo cuentas de debe y haber recomendadas por clase.
- Ejecución determinista en CPU con latencia muy baja (0,01 ms mediana por muestra).
- Ejecución en navegador y en el borde mediante ONNX Runtime.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al indonesio.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Auto-codificación contable en Odoo 18/19 Sharia: el clasificador recibe la descripción del memorando de una transacción y devuelve la etiqueta ZISWAF, que el módulo de ERP traduce a un borrador de asiento con las cuentas de debe y haber recomendadas.
- Pre-triaje de donaciones y memorandos de donantes: en una LAZ (Lembaga Amil Zakat) o un Nazhir Wakaf, el modelo clasifica automáticamente los memorandos entrantes para separar zakat, infak y wakaf antes de la revisión humana.
- Copiloto educativo de contabilidad islámica: integrado en una aplicación web estática, el modelo sugiere la clasificación y el estándar aplicable (PSAK 412 o PSAK 109) para fines formativos.
- Validación de asientos en pipelines de CI/CD: al ser determinista y de tamaño mínimo, puede ejecutarse en pruebas automáticas que verifiquen que un memorando dado se enruta a la cuenta esperada.
- Procesamiento en el borde o en navegador: su tamaño (10 KB en ONNX) permite desplegarlo en dispositivos con recursos limitados o en el cliente sin enviar datos financieros a un servidor.
- Filtrado y enrutamiento en sistemas de gestión documental: clasificar memorandos de transacciones antes de archivarlos en el expediente contable correspondiente (wakaf permanente, temporero, zakat, etc.).
- Detección de inconsistencias: comparar la etiqueta sugerida por el modelo con la cuenta asignada manualmente para señalar posibles errores de codificación.

## Benchmarks y rendimiento

Evaluación sobre 80 memorandos retenidos en indonesio, sin solapamiento de frases con los 240 de entrenamiento:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9250 |
| Macro F1 | 0,9261 |
| Latencia mediana ONNX Runtime (CPU) | 0,0100 ms |
| Diferencia máxima de probabilidad ONNX vs Safetensors | 1,94e-07 |

| Clase | Precision | Recall | F1 | Soporte |
|---|---:|---:|---:|---:|
| `wakaf_permanen` | 1,0000 | 1,0000 | 1,0000 | 10 |
| `wakaf_temporer` | 1,0000 | 0,9000 | 0,9474 | 10 |
| `hasil_pengelolaan_wakaf` | 0,9000 | 0,9000 | 0,9000 | 10 |
| `penyaluran_mauquf_alaih` | 0,8182 | 0,9000 | 0,8571 | 10 |
| `penerimaan_zakat` | 0,9000 | 0,9000 | 0,9000 | 10 |
| `penyaluran_asnaf_zakat` | 0,8182 | 0,9000 | 0,8571 | 10 |
| `infak_sedekah_terikat` | 1,0000 | 1,0000 | 1,0000 | 10 |
| `infak_sedekah_tidak_terikat` | 1,0000 | 0,9000 | 0,9474 | 10 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; el modelo cabe en memoria de CPU (menos de 1 MB de pesos y vocabulario).
- GPU recomendadas: no requiere GPU; funciona en CPU con ONNX Runtime (`CPUExecutionProvider`).
- Cabe en cualquier GPU de consumo, pero no es necesario usarla.
- Opciones de despliegue: ONNX Runtime (Python, JavaScript/web, C++), carga de pesos vía Safetensors con NumPy, y cualquier entorno que admita un grafo ONNX.
- Latencia y throughput: latencia mediana declarada de 0,01 ms por muestra en CPU; el throughput no se documenta, pero al ser un modelo lineal será muy alto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ziswaf-account-classifier-onnx` | 2.312 | no disponible | Accuracy 0,925 en 80 muestras | Apache 2.0 | Hugging Face |
| Clasificadores TF-IDF genéricos (scikit-learn) | variable | no disponible | no disponible | variable | genérica |
| Modelos transformer en indonesio (p. ej. IndoBERT) | ~124 M | 512 tokens | no disponible para esta tarea | variable | Hugging Face |

No se dispone de comparaciones directas publicadas con alternativas equivalentes para esta taxonomía contable islámica.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena exclusivamente con memorandos de Indonesia y con la taxonomía PSAK 412/109; puede fallar ante variantes regionales, terminología no estándar o mezcla de idiomas.
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede asignar una clase incorrecta con alta confianza; las sugerencias deben revisarse por el consejo de supervisión sharia (DPS) y el personal contable.
- Limitaciones de contexto o idioma: solo indonesio; no está diseñado para memorandos largos ni para contexto conversacional.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor exige que las sugerencias automáticas no sustituyan la gobernanza humana del DPS, el Nazhir autorizado ni las aprobaciones legales de ruislag.
- Caveat para producción: no debe usarse para operaciones híbridas complejas, mezcla de fondos halal/no halal ni transferencias de activos bajo la UU N.º 41/2004 sin revisión humana; la evaluación se basa en solo 80 muestras, lo que limita la generalización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/ziswaf-account-classifier-onnx
- Demo interactiva y copiloto web: https://huggingface.co/spaces/ridloabelian/ziswaf-psak-copilot
- Dataset de referencia: https://huggingface.co/datasets/ridloabelian/indonesian-ziswaf-standards
- Módulos Odoo para wakaf: https://github.com/ridloabelian/waqf-odoo-modules
- Módulos Odoo para zakat: https://github.com/ridloabelian/zakat-odoo-modules
