# tejes49/indic-name-matcher

## Resumen
Indic Name Matcher es un modelo de clasificación de texto ultracompacto (3.292.417 parámetros) desarrollado por el usuario tejes49 y publicado en Hugging Face bajo licencia Apache 2.0. Resuelve la verificación de nombres en procesos KYC indios: determina si dos nombres escritos, posibles en distintos alfabetos índicos o en inglés romanizado, pertenecen a la misma persona. Emite una etiqueta de tres clases (SAME, NEEDS_PROOF o DIFFERENT) acompañada de una razón que explica la decisión.

El modelo es un transformer pequeño distribuido como ONNX (3,4 MB aproximadamente) acompañado de un único archivo Python. Se ejecuta íntegramente en CPU con dependencias mínimas (numpy y onnxruntime) y alcanza unos 22 pares por segundo en una CPU gratuita de Google Colab. Soporta inglés, hindi, tamil, telugu, bengalí, gujarati, maratí, canarés y malayo.

Su relevancia actual radica en la comparación con modelos juez grandes: frente a un juez de 4,5 GB sobre Qwen3.5-4B, este modelo obtiene cifras próximas (97,3 % frente a 100,0 % en test.jsonl; 95,5 % frente a 98,8 % en test_xscript.jsonl) con un modelo tres órdenes de magnitud más pequeño. Fue creado y actualizado el 28 de noviembre de 2026 (dos segundos de diferencia entre creación y actualización) y registra 0 descargas y 0 "likes" en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer pequeño |
| Parametros totales | 3.292.417 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa pares de palabras individuales) |
| Tipos de cuantizacion | ONNX (formato nativo; no se documentan cuantizaciones adicionales) |
| Idiomas soportados | en, hi, ta, te, bn, gu, mr, kn, ml |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,0 GB (3,4 MB según la model card) |

## Arquitectura y entrenamiento

El modelo es un transformer de 3.292.417 parámetros que recibe dos palabras unitarias como entrada y produce la probabilidad de que ambas representen el mismo nombre, atravesando las ocho escrituras índicas mencionadas o su forma romanizada. La lógica completa no reside únicamente en la red: un conjunto de reglas deterministas segmenta cada nombre completo en palabras, elimina títulos (Mr, Smt, Thiru, श्रीमती, etc.), expande abreviaturas (Mohd/Md/Kr), interpreta iniciales incluso cuando aparecen deletreadas (p. ej. எஸ்.), gestiona el formato `APELLIDO, NOMBRE`, une palabras partidas (Senthil Kumar = Senthilkumar) y alinea las palabras ponderando los resultados del modelo.

La decisión final aplica umbrales: probabilidades inferiores a 0,5 se consideran nombres distintos, a partir de 0,85 se consideran el mismo y en el intervalo intermedio se devuelve NEEDS_PROOF. La política de etiquetado replica las reglas de anotación publicadas en el benchmark de pares de nombres KYC indios: las partes faltantes o las iniciales requieren prueba adicional, mientras que un nombre de pila o intermedio distinto, o una inicial contradictoria, implica DIFFERENT.

El conjunto de entrenamiento procede de Aksharantar (AI4Bharat; CC-BY 4.0 / CC0), únicamente del split de entrenamiento, en 8 idiomas y priorizando entidades nombradas; todos los términos de los splits de validación y prueba de Aksharantar se excluyeron. Se construyeron pares nativos frente a romanizados, variantes ortográficas romanizadas, la misma palabra en dos escrituras (mismo nombre) y nombres parecidos reales o con cambios de una letra (Kumar/Kumari, por ejemplo). Como referencia de ponderación se empleó la lista swami93/indian-names-1.5M y los pares de AryanM121/indian-kyc-name-pairs-v6. No se documenta en el material disponible el uso de RLHF o DPO.

## Capacidades
- Clasificación binaria/ternaria de coincidencia de nombres entre scripts índicos y romanización.
- Salida interpretable: etiqueta (SAME, NEEDS_PROOF, DIFFERENT) más un motivo explícito (por ejemplo, SCRIPT_VARIANT, MISSING_PART, GIVEN_NAME_MISMATCH).
- Emparejamiento de nombres con títulos, abreviaturas, iniciales y formatos documentales (APELLIDO, NOMBRE).
- Detección de palabras compuestas: empareja "Senthil Kumar" con "Senthilkumar".
- Reconocimiento de la misma palabra escrita en dos alfabetos distintos.
- Tratamiento multilingüe de nombres en inglés, hindi, tamil, telugu, bengalí, gujarati, maratí, canarés y malayo.
- Ejecución ligera en CPU con ONNX; no requiere GPU ni dependencias de deep learning completas.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es un clasificador de pares.

## Casos de uso
- **Onboarding KYC de instituciones financieras**: el modelo decide automáticamente si el nombre de la cuenta coincide con el del documento de identidad; los casos SAME continúan sin revisión y los NEEDS_PROOF se enrutan a un operador humano.
- **Verificación cruzada de documentos**: compara el nombre presente en el PAN, Aadhaar o tarjeta electoral con el formulario rellenado por el cliente, validando transliteraciones del hindi, tamil, telugu, etc. al inglés.
- **Conciliación de registros (entity resolution)**: deduplica entradas en bases de cliente cuando el listado procede de fuentes distintas (bancos, telecomunicaciones, comercios) y el mismo titular aparece con distintas transcripciones.
- **Cumplimiento de listas de sanciones y PEP**: comprueba coincidencias de nombres contra listados internacionales en inglés frente a formularios en alfabetos índicos, usando DIFFERENT para descartar falsos positivos evidentes.
- **Procesamiento en entornos desconectados o de bajo coste**: por su dependencia mínima (numpy + onnxruntime) y ejecución en CPU, puede empaquetarse en servicios perimetrales o en instancias sin GPU para validaciones masivas.
- **Pre-filtro en pipelines de machine learning**: actúa como primera fase rápida (~22 pares/s en CPU) antes de invocar un juez LLM más costoso solo en los casos dudosos.
- **Generación de conjuntos etiquetados de auditoría**: su salida con motivo (SCRIPT_VARIANT, MISSING_PART, etc.) sirve para generar logs explicables que cumplen requisitos regulatorios de trazabilidad.

## Benchmarks y rendimiento

La model card reporta Macro-F1 y porcentaje de falsos positivos (proporción de pares no SAME erróneamente clasificados como SAME) sobre particiones de prueba derivadas de AryanM121/indian-kyc-name-pairs-v6.

| Test set | n | right % | este modelo (Macro-F1 / FP %) | mejor fuzzy | juez 4B |
|---|---|---|---|---|---|
| test.jsonl | 440 | 97,3 | 97,3 / 0,4 | 47,9 / 6,2 | 100,0 / 0,0 |
| test_v2.jsonl | 440 | 97,7 | 97,7 / 0,4 | 49,7 / 6,7 | 99,1 / 0,0 |
| test_xscript.jsonl | 330 | 95,5 | 95,5 / 0,0 | 16,4 / 0,0 | 98,8 / 0,0 |
| test_ood_india.jsonl | 150 | 78,0 | 78,2 / 17,0 | 46,2 / 23,0 | 94,1 / 3,0 |
| test_docformat.jsonl | 180 | 93,9 | 93,8 / 3,3 | 51,1 / 23,3 | 100,0 / 0,0 |
| test_akblind.jsonl | 200 | 95,5 | 64,5 / 1,0 | 22,2 / 0,0 | no disponible |
| test_realspell.jsonl | 230 | 99,1 | 66,1 / 0,0 | 17,2 / 0,0 | no disponible |
| hand_test (propio, no ciego) | 191 | 93,2 | 93,4 / 7,2 | 44,3 / 11,6 | no disponible |

Resultados adicionales citados: en Aksharantar-blind (palabras nunca vistas en entrenamiento) acierta el 95,5 % y acepta un 1/100 de nombres distintos (el juez 4B reporta 94,0 % y 5/100).

Nota metodológica de la model card: la proporción de palabras de test también presentes en entrenamiento varía entre particiones (0 % en test_akblind y test_realspell, 8,3–8,7 % en test/test_v2, 33,9–34,7 % en ood_india/xscript y 43,4 % en docformat). Los dos umbrales se ajustaron en 4.000 filas de train_v6 y nunca en un split de prueba.

## Requisitos de hardware
- VRAM estimada: no requiere GPU; el artefacto ONNX ocupa unos 3,4 MB y se ejecuta en CPU.
- GPU recomendadas: innecesarias; funcionará en cualquier CPU moderna. Compatible de facto con cualquier GPU por el runtime ONNX si se desea.
- Cabe en cualquier hardware consumer, desde Raspberry Pi hasta portátiles o Colab gratuito.
- Rendimiento medido: ~22 pares de nombres por segundo en CPU gratuita de Google Colab.
- Opciones de despliegue: `onnxruntime` + `numpy` en Python, con el archivo `namematch.py` incluido; también puede exportarse a servicios de ONNX Runtime o integrarse en microservicios.
- Latencia: no disponible de forma agregada; el throughput reportado (22 pares/s) implica del orden de decenas de milisegundos por par en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato / tamaño | Test principal (right %) | FP % (mejor caso) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tejes49/indic-name-matcher | 3,29 M | ONNX, 3,4 MB | 97,3–97,7 % (test/test_v2) | 0,0–0,4 % | Apache 2.0 | Hugging Face |
| AryanM121/kyc-name-match-judge-qwen3.5-4b-v6 | ~4 B (juez 4B) | 4,5 GB (no verificado en el material) | 99,1–100 % | 0,0 % (3,0 % en OOD) | no disponible | Hugging Face |
| Fuzzy matching (baseline reimplementado en la model card) | no aplica | no aplica | 16–51 % | 6–23 % | no aplica | no aplica |
| Otros modelos contemporáneos | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La ventaja del juez 4B se concentra en los conjuntos fuera de distribución (test_ood_india: 94,1 % frente a 78,2 %) y en los casos blind no evaluados por la referencia. Este modelo gana en tamaño (3,4 MB frente a 4,5 GB) y en coste operativo (CPU frente a GPU).

## Limitaciones y advertencias
- **Cobertura limitada de scripts**: no trata urdu, punyabí ni oriya, y muy probablemente tenga lagunas en nombres extremadamente raros o apodos (por ejemplo "Bunty" = "Rajesh").
- **Ortografía romanizada**: asume hábitos ortográficos índicos al romanizar; las transliteraciones irregulares fuera de ese patrón pueden clasificarse como DIFFERENT o NEEDS_PROOF.
- **Rendimiento degradado fuera de distribución**: en test_ood_india cae a 78,2 % y el FP sube al 17,0 %; en test_akblind y test_realspell baja al 64,5 % y 66,1 % respectivamente (frente al 95,5 % y 99,1 % esperados, según el propio autor).
- **Fugas accidentales en benchmark**: en test_docformat el 43,4 % de palabras ya estaban en entrenamiento; los resultados deben interpretarse con cautela.
- **hand_test no ciego**: fue redactado por el autor antes del entrenamiento pero no es ciego.
- **Función limitada**: solo comprueba nombres, no demuestra identidad; la model card recomienda usar la salida para enrutar casos y que una persona valide NEEDS_PROOF.
- **Advertencia de producción**: los umbrales (0,5 y 0,85) se ajustaron en 4.000 filas de un conjunto de entrenamiento; si los datos reales lo distribuyen de forma diferente, deben recalibrarse.
- **Licencia Apache 2.0**: permite uso comercial sin restricciones relevantes, pero los datos de entrenamiento de origen (Aksharantar) están bajo CC-BY 4.0 / CC0 y conviene mantener las atribuciones correspondientes.
- **Rareza del modelo**: 0 descargas y 0 likes en el momento de redactar la ficha; no existen evaluaciones independientes ni reportes externos verificado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tejes49/indic-name-matcher
- Dataset Aksharantar (AI4Bharat): https://huggingface.co/datasets/ai4bharat/Aksharantar
- Dataset pares KYC indios v6: https://huggingface.co/datasets/AryanM121/indian-kyc-name-pairs-v6
- Lista de nombres de referencia: https://huggingface.co/swami93/indian-names-1.5M
- Modelo juez comparado: https://huggingface.co/AryanM121/kyc-name-match-judge-qwen3.5-4b-v6
- Paper/blog/repos adicionales: no disponible
