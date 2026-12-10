# ridloabelian/ziswaf-account-classifier-onnx

## Resumen

El modelo `ziswaf-account-classifier-onnx` es un clasificador de texto especializado en el dominio de las finanzas sociales islámicas (ZISWAF: zakat, infak, sedekah y wakaf) en indonesio. Lo desarrolla el usuario de Hugging Face ridloabelian y su función es asignar memorandos contables de entidades gestoras de wakaf (nazhir) y de organismos recaudadores de zakat (LAZ) a una de ocho categorías contables reguladas por las normas contables indonesias PSAK 412 y PSAK 109. No es un modelo generativo: es un clasificador determinista pensado para auto-codificación de asientos en ERP Odoo 18/19 y para ejecución en navegador o dispositivos de borde mediante ONNX Runtime.

Técnicamente es un pipeline clásico de procesamiento de lenguaje natural: vectorización TF-IDF con n-gramas de palabra (1,2) y de carácter `char_wb` de tamaño 4, con 256 características y normalización L2, seguido de una regresión logística multinomial. El artefacto es minúsculo (unos 10,8 KB en ONNX y 9,4 KB en safetensors) y declara 2.312 parámetros totales. Está entrenado sobre 240 memorandos sintéticos o curados y evaluado sobre 80 memorandos retenidos sin solapamiento de frases.

Su relevancia actual es de nicho pero muy concreta: cubre un hueco de cumplimiento normativo en el software contable islámico indonesio, donde la clasificación manual de memorandos es propensa a errores y la trazabilidad ante el consejo supervisor de sharia (DPS) es obligatoria. La licencia Apache 2.0 y su tamaño lo hacen trivialmente desplegable incluso en entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF (n-gramas de palabra (1,2) y de carácter `char_wb` de 4, sublinear) + regresión logística multinomial L2 |
| Parametros totales | 2.312 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo opera sobre el texto completo del memorando, sin ventana declarada) |
| Tipos de cuantizacion | No disponible (pesos en float32; el artefacto ONNX ya es de 10.763 bytes) |
| Idiomas soportados | Indonesio (`id`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`) y safetensors (`model.safetensors`), más `vocab.json`, `label_map.json` y `config.json` |

## Arquitectura y entrenamiento

La arquitectura no es un transformer sino un modelo lineal sobre características dispersas. La entrada de texto se transforma en un vector TF-IDF de 256 dimensiones que combina n-gramas de palabra de orden 1 y 2 con n-gramas de carácter `char_wb` de tamaño 4, ponderados de forma sublineal y normalizados en L2. Sobre ese vector se aplica una regresión logística multinomial de 8 clases con pesos en float32. El modelo exportado a ONNX acepta un tensor de entrada float32 y produce probabilidades por clase; la paridad numérica entre la implementación ONNX y la de safetensors/NumPy declara una diferencia máxima de probabilidad de 1,94e-07.

El entrenamiento se realizó sobre 240 memorandos contables de ZISWAF en indonesio, con una partición de evaluación de 80 memorandos retenidos y sin solapamiento de frases con el conjunto de entrenamiento. No se documenta en la información disponible el uso de RLHF, DPO ni ningún proceso de ajuste por preferencias, algo coherente con un clasificador lineal supervisado. La innovación destacable no es algorítmica sino de ingeniería: la taxonomía de 8 clases está mapeada directamente a códigos de plan contable (CoA) de Odoo conforme a PSAK 412 y PSAK 109, lo que convierte la salida del clasificador en una sugerencia de asiento contable con cuentas de debe y haber predefinidas.

## Capacidades

- Clasificación de texto en 8 clases contables: `wakaf_permanen`, `wakaf_temporer`, `hasil_pengelolaan_wakaf`, `penyaluran_mauquf_alaih`, `penerimaan_zakat`, `penyaluran_asnaf_zakat`, `infak_sedekah_terikat` e `infak_sedekah_tidak_terikat`.
- Mapeo de cada clase a cuentas de debe y haber recomendadas según PSAK 412 (112) y PSAK 109, con referencias a la legislación indonesia (UU 41/2004, UU 23/2011, reglamentos BWI).
- Inferencia determinista y de latencia muy baja: mediana de 0,0100 ms por muestra en CPU con ONNX Runtime.
- Ejecución en navegador y en dispositivos de borde gracias al formato ONNX y al tamaño reducido del artefacto.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento. Es exclusivamente un clasificador de una sola pasada.
- Capacidad multilingüe limitada al indonesio; no se declaran otros idiomas.

## Casos de uso

- Auto-codificación de asientos en Odoo 18/19: el clasificador recibe el memorando del donante o del beneficiario y sugiere la cuenta contable de debe y haber, reduciendo el tiempo de registro manual en los módulos de wakaf y zakat del autor.
- Pre-triaje de memorandos de donantes en una LAZ: antes de que un contable revise el documento, el modelo asigna una categoría preliminar y marca los casos de baja confianza para revisión humana.
- Enrutamiento de transacciones en tiempo real en el front-end: al ejecutarse en ONNX Runtime dentro del navegador, permite validar y categorizar un memorando mientras el operador lo introduce, sin enviar datos a un servidor.
- Copiloto educativo de contabilidad sharia: la demo interactiva del autor usa el modelo para explicar a estudiantes qué norma PSAK aplica a un memorando concreto y qué asiento se deriva.
- Auditoría y conciliación: clasificar lotes históricos de memorandos para detectar asientos mal codificados y generar informes de cumplimiento ante el DPS.
- Integración en pipelines de CI/CD de módulos Odoo: como test de regresión, verificar que los memorandos de referencia siguen clasificándose en la categoría esperada tras cambios en el módulo contable.
- Procesamiento en dispositivos sin GPU o con conectividad intermitente en oficinas de nazhir rurales, donde el despliegue de un modelo grande no es viable.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card sobre 80 memorandos retenidos (sin verificación independiente, campo `verified: false`):

| Metrica | Valor |
|---|---|
| Exactitud (accuracy) | 0,9250 |
| F1 macro | 0,9261 |
| Latencia mediana por muestra (ONNX Runtime, CPU) | 0,0100 ms |
| Diferencia máxima de probabilidad ONNX vs safetensors/NumPy | 1,94e-07 |

Desglose por clase declarado por el autor:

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

No se han publicado en la información disponible comparaciones con otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada: prácticamente nula; el modelo ONNX ocupa 10.763 bytes y los pesos safetensors 9.448 bytes, por lo que cabe en memoria de cualquier CPU.
- GPU recomendadas: ninguna necesaria. Funciona en CPU con ONNX Runtime (`CPUExecutionProvider`).
- Cabe en cualquier GPU de consumo e incluso en navegador y dispositivos de borde; no requiere CUDA.
- Opciones de despliegue: ONNX Runtime (Python, JavaScript/Web, C++), carga directa de safetensors con NumPy, e integración en el ERP Odoo mediante los módulos del autor. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: latencia mediana declarada de 0,0100 ms por muestra en CPU. El throughput no se documenta, pero por la naturaleza del modelo es del orden de decenas de miles de inferencias por segundo en un solo núcleo.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables de clasificación de memorandos contables ZISWAF en indonesio. Las alternativas genéricas serían clasificadores de texto multilingües basados en transformers (por ejemplo, variantes de XLM-R o IndoBERT), pero no se han encontrado datos de rendimiento de estos sobre este dominio concreto, por lo que la comparación cuantitativa no está disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `ziswaf-account-classifier-onnx` | 2.312 | No disponible | Apache 2.0 | Hugging Face (ONNX y safetensors) |
| Clasificadores transformer multilingües genéricos | No disponible | No disponible | Variable | Hugging Face |
| Modelos específicos de finanzas islámicas en indonesio | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo solo cubre indonesio y el dominio contable ZISWAF; fuera de ese ámbito las predicciones no son fiables.
- Entrenado con solo 240 memorandos y evaluado con 80; el conjunto es pequeño y probablemente sintético o curado, lo que limita la generalización a vocabulario y formatos reales no vistos.
- Las métricas declaradas no están verificadas de forma independiente (`verified: false`); deben tomarse como indicativas.
- Las clases `penyaluran_mauquf_alaih` y `penyaluran_asnaf_zakat` presentan la precisión más baja (0,8182), por lo que son las más propensas a falsos positivos.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificación errónea en memorandos ambiguos, híbridos o con mezcla de fondos halal y no halal.
- La model card establece explícitamente que las sugerencias nunca deben sustituir la supervisión del Dewan Pengawas Syariah (DPS), la gobernanza del nazhir con licencia ni las aprobaciones legales de ruislag para acuerdos híbridos o transferencias de activos bajo la UU 41/2004.
- Uso previsto limitado a sugerencia de borrador de asiento, pre-triaje de memorandos y copilotos educativos; no está diseñado para decisiones contables o legales autónomas.
- La licencia Apache 2.0 permite uso comercial, pero el cumplimiento normativo sharia y contable recae en el implementador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/ziswaf-account-classifier-onnx
- Dataset de referencia: https://huggingface.co/datasets/ridloabelian/indonesian-ziswaf-standards
- Demo interactiva y copiloto web: https://huggingface.co/spaces/ridloabelian/ziswaf-psak-copilot
- Módulos Odoo de wakaf: https://github.com/ridloabelian/waqf-odoo-modules
- Módulos Odoo de zakat: https://github.com/ridloabelian/zakat-odoo-modules
