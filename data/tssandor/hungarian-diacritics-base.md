# tssandor/hungarian-diacritics-base

## Resumen

hungarian-diacritics-base es un modelo de restauración de diacríticos (acentos y diéresis) para húngaro, desarrollado por tssandor bajo la marca MerahModels. Su función es tomar texto húngaro escrito sin acentos (por ejemplo, procedente de teclados, OCR defectuoso, pipelines de datos o entradas de usuario) y reintroducir los diacríticos correctos sobre las vocales existentes, sin añadir, eliminar ni reescribir palabras. Resuelve un problema muy concreto del húngaro: cientos de pares de palabras cambian de significado por un solo acento (*var* "costra" frente a *vár* "castillo/espera", *bor* "vino" frente a *bőr* "piel").

Técnicamente es un modelo de etiquetado de tokens (token classification) construido sobre el backbone BERT húngaro `SZTAKI-HLT/hubert-base-cc` de 12 capas, al que se añade una cabeza de fusión a nivel de carácter de 2 capas. El resultado se distribuye como ONNX cuantizado a Int8 (109,16 MB) y con un runtime Python independiente que solo requiere `numpy` y `onnxruntime`, sin `transformers` ni PyTorch.

Es relevante porque ofrece una alternativa determinista y de licencia Apache-2.0 a los LLM generativos para esta tarea: al enmascarar a `-inf` cualquier acento no válido y actuar solo sobre vocales ya presentes, elimina por diseño el riesgo de alucinación o de alterar el contenido del texto. Está pensado como modelo de precisión máxima frente a su variante `small`, más ligera y orientada a navegador y edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (HuBERT húngaro, 12 capas) con cabeza de fusión a nivel de carácter de 2 capas |
| Parametros totales | no disponible (repo de 0,1 GB; artefacto Int8 de 109,16 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Int8 (ONNX); el autor reporta además resultados en PyTorch BF16 |
| Idiomas soportados | húngaro (hu) e inglés (en, como idioma a proteger en texto mixto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`), con `vocab.json`, `vocab.txt` y `restore_hu_base.py` |

## Arquitectura y entrenamiento

El modelo parte del backbone `SZTAKI-HLT/hubert-base-cc`, un BERT húngaro de 12 capas preentrenado, y le superpone una cabeza de clasificación a nivel de carácter que predice el diacrítico válido para cada vocal del texto. La predicción se restringe estrictamente a las vocales ya presentes (`a, e, i, o, u, õ, û`) y a los acentos válidos del húngaro (`á, é, í, ó, ö, ő, ú, ü, ű`), aplicando una máscara `-inf` a cualquier etiqueta inválida. Esta restricción estructural es la que garantiza que el modelo no pueda inventar, eliminar o reescribir palabras: solo puede "acentuar" lo que ya está escrito.

Según la model card, el entrenamiento emplea datos derivados de `HuggingFaceFW/fineweb-2`, `HuggingFaceFW/finepdfs` y `HuggingFaceFW/fineweb-edu`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO (poco probables en un modelo de etiquetado). El modelo incluye una función de reparación de codificación Latin-1 heredada, que convierte caracteres como `õ` y `û` en `ő` y `ű` respectivamente. El runtime distribuido incorpora un tokenizador WordPiece BERT cased implementado en Python puro, lo que elimina la dependencia de la librería `transformers`.

## Capacidades

- Restauración de diacríticos en texto húngaro sin acentos, operando únicamente sobre vocales existentes.
- Desambiguación de pares mínimos dependientes de contexto (*var*/*vár*, *bor*/*bőr*, *örült*/*őrült*).
- Protección de tokens que no deben acentuarse: URLs, rutas de código, identificadores, términos en inglés y texto Hunglish (húngaro mezclado con inglés).
- Reparación de codificación Latin-1 heredada (`õ`→`ő`, `û`→`ű`).
- Preservación de texto ya correcto: tasa de falsa edición muy baja sobre texto limpio.
- Ejecución determinista sin generación libre de texto, por lo que no puede alucinar contenido.
- Inferencia en CPU sin PyTorch ni `transformers` (solo `numpy` y `onnxruntime`).
- Interfaz de línea de comandos incluida (`restore_hu_base.py --model-dir . "texto"`).
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido: es un modelo especializado de etiquetado.

## Casos de uso

- Normalización de texto introducido por usuarios: en formularios, chats o comentarios donde el usuario escribe sin acentos por comodidad o por teclado no húngaro, el modelo restaura la forma correcta antes de almacenar o mostrar el texto, con latencia de milisegundos en CPU.
- Limpieza de corpus para entrenamiento de modelos: los datasets web en húngaro suelen contener texto sin diacríticos o con codificación Latin-1 corrupta; este modelo repara las vocales antes de alimentar pipelines de preentrenamiento o fine-tuning, y su licencia Apache-2.0 permite uso comercial.
- Post-procesado de OCR: los motores de OCR pierden con frecuencia diéresis y acentos dobles húngaros; el modelo actúa como etapa de corrección posterior, protegiendo además URLs y fragmentos de código que aparezcan en el documento escaneado.
- Preprocesado para TTS y subtitulado: la pronunciación húngara depende de los diacríticos, por lo que restaurarlos antes de la síntesis de voz mejora la prosodia y evita errores de lectura en palabras ambiguas como *var*/*vár*.
- Búsqueda y recuperación de información: normalizar tanto las consultas como el índice con el mismo restaurador reduce fallos de coincidencia cuando parte del corpus está acentuado y parte no.
- Integración en editores y correctores: como corrector ligero de acentos en extensiones de editor o webs, ejecutándose en el cliente o en un servicio CPU de bajo coste gracias a su tamaño de 109 MB.
- Protección en texto técnico mixto: en documentación de desarrollo con términos en inglés, rutas y URLs, el modelo mantiene intactos los tokens protegidos (tasa de falso acento del 0,10 %), lo que lo hace apto para repositorios y wikis bilingües.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset (config, split) | Metrica | Valor |
|---|---|---|---|
| Restauracion de diacriticos hungaros | tssandor/hungarian-diacritics-bench (minimal_pairs, test) | Minimal-Pair Target Accuracy (Int8 CPU) | 0,9449 (257/272) |
| Restauracion de diacriticos hungaros | tssandor/hungarian-diacritics-bench (hunglish_and_code, test) | Protected Token False-Accent Rate (Int8 CPU) | 0,0010 (1/985) |

Datos adicionales citados en la model card, fuera del model-index:

| Metrica | base (Int8) | small (Int8) | Referencia externa |
|---|---|---|---|
| Precision en pares minimos (test) | 94,49 % (95,96 % en PyTorch BF16) | 89,34 % | hunaccent: 41,9 pp por debajo de base |
| Falso acento en Hunglish/URL/codigo | 0,10 % | 0,30 % | no disponible |
| Tasa de falsa edicion en texto limpio | 0,008 % (2/24.466 vocales) | 0,029 % | no disponible |
| Precision en prosa general no vista | 99,23 % | 99,34 % | no disponible |
| Precision en HPLT OOD | 99,07 % | 99,16 % | no disponible |

Latencia declarada en CPU: 7,05 ms de mediana en textos cortos y 10,16 ms en uso general.

## Requisitos de hardware

- El artefacto principal es un ONNX Int8 de 109,16 MB; la inferencia completa cabe holgadamente en memoria de cualquier CPU moderna.
- No requiere GPU: el autor reporta latencias de 7-10 ms en CPU, suficiente para uso interactivo.
- GPU recomendadas: no aplica; cualquier GPU sirve para acelerar `onnxruntime` (por ejemplo, una RTX 4090 o una A100) si se necesita procesar grandes volúmenes en lote, pero no es un requisito.
- Cabe en cualquier equipo consumer, incluidos portátiles de gama baja y entornos sin acelerador.
- Opciones de despliegue: `onnxruntime` en CPU, servicio Python con `restore_hu_base.py`, o exportación a otros runtimes ONNX; no está pensado para vLLM, TGI ni llama.cpp, que son para modelos generativos.
- Throughput estimado: no disponible de forma agregada; a partir de la latencia mediana de 7-10 ms por llamada se puede estimar un orden de decenas a centenares de peticiones por segundo y núcleo, pero el dato no está publicado.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Precision pares minimos | Falso acento Hunglish | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| hungarian-diacritics-base (este) | 109,16 MB Int8 | no disponible | 94,49 % (Int8) | 0,10 % | Apache-2.0 | ONNX en Hugging Face |
| tssandor/hungarian-diacritics-small | 9,21 MB | no disponible | 89,34 % (Int8) | 0,30 % | Apache-2.0 (segun model card) | ONNX/WASM en Hugging Face |
| hunaccent | no disponible | no disponible | 41,9 pp por debajo de base | no disponible | no disponible | no disponible |

La variante `small` es aproximadamente 2 veces más rápida y está pensada para navegador y edge; curiosamente supera ligeramente a `base` en prosa general no vista (99,34 % frente a 99,23 %), por lo que la elección entre ambas depende de si prima la precisión en pares mínimos y texto mixto o el coste y el despliegue en cliente.

## Limitaciones y advertencias

- Solo cubre húngaro (con protección de tokens en inglés); no es un modelo multilingüe general.
- No genera texto ni razona: únicamente etiqueta vocales existentes, por lo que no corrige palabras mal escritas, errores gramaticales ni vocales ausentes.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- La longitud máxima de contexto no está documentada; textos muy largos requerirán segmentación por parte del usuario.
- Riesgo de sesgo hacia las formas más frecuentes del húngaro en casos ambiguos no cubiertos por los pares mínimos evaluados.
- Aunque el diseño determinista reduce el riesgo de alucinación, puede producir falsos acentos en tokens atípicos no vistos (tasa medida del 0,10 % en Hunglish/código).
- La licencia Apache-2.0 permite uso comercial, pero conviene conservar los avisos de atribución correspondientes al modelo base `SZTAKI-HLT/hubert-base-cc`.
- Para producción, validar el comportamiento sobre el dominio concreto (OCR, jerga, nombres propios) antes de desplegar, dado que las métricas publicadas proceden de un benchmark propio del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tssandor/hungarian-diacritics-base
- Variante small: https://huggingface.co/tssandor/hungarian-diacritics-small
- Modelo base: https://huggingface.co/SZTAKI-HLT/hubert-base-cc
- Codigo fuente y aplicacion de prueba local: https://github.com/tssandor/hungarian-diacritics
- Demo en navegador (tier small): https://huggingface.co/spaces/tssandor/hungarian-diacritics
- Perfil del autor: https://huggingface.co/tssandor
- Benchmark: tssandor/hungarian-diacritics-bench (configs `minimal_pairs` y `hunglish_and_code`)
