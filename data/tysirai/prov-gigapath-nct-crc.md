# tysirai/Prov-GigaPath-NCT-CRC

## Resumen

Prov-GigaPath-NCT-CRC es un modelo de clasificacion multiclase de imagenes histopatologicas de cancer colorrectal publicado por Tysirai y alojado en Hugging Face bajo el identificador `tysirai/Prov-GigaPath-NCT-CRC`. No es un modelo entrenado desde cero: es un grafo de inferencia que reutiliza el encoder congelado de Prov-GigaPath (Xu et al., *Nature* 2024), un ViT-B/16 con arquitectura LongNet para patologia digital a nivel de whole-slide, y le anade una cabeza lineal de regresion logistica entrenada sobre los nueve tipos de tejido de NCT-CRC-HE.

El modelo resuelve la tarea de clasificacion de teselas (patches) de tejido de colon en nueve clases, con aplicaciones en investigacion de oncologia digestiva y control de calidad de pipelines de patologia digital. Su relevancia practica radica en que proporciona una cabeza ya ajustada y reproducible (receta `probe/1`, `gigapath-crc-v1.yaml`) sobre un encoder de referencia, lo que permite obtener ~96,75 % de accuracy en CRC-VAL-HE-7K sin reentrenar el encoder.

No es un modelo de lenguaje: no genera texto ni soporta instrucciones. El repositorio no contiene los pesos del encoder (que se cargan desde `prov-gigapath/prov-gigapath`, repositorio con acceso restringido) sino unicamente la cabeza lineal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph de inferencia sobre encoder ViT-B/16 (Prov-GigaPath, patch 16, LongNet) congelado + cabeza lineal de regresion logistica multinomial sklearn (9 clases) |
| Parametros totales | No disponible (el tamano del repo es 0.0 GB; el recuento de parametros no esta verificado y no debe inferirse de el) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de tipo imagen, teselas histopatologicas) |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones; la receta indica autocast float16 solo en GPU y float32 en CPU) |
| Idiomas soportados | No aplica / no disponibles |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: CC-BY-4.0 |
| Formato de pesos | safetensors (segun tags del repositorio); el encoder externo se carga como `pytorch_model.bin` desde prov-gigapath/prov-gigapath en el commit `64f9e26c15019f2d4f6d9113c6822f88bb16b01b`, con verificacion SHA-256 |

## Arquitectura y entrenamiento

El encoder base es Prov-GigaPath (ViT-B/16 equipado con LongNet), un modelo fundacional de patologia digital entrenado por Kangyu Xu et al. sobre portales reales de whole-slide (pretraining con diapositivas no divulgadas publicamente de forma individual). En este repositorio el encoder se congela y no se modifica: sus pesos no residen en el repo, sino que el grafo los descarga de `prov-gigapath/prov-gigapath` en el commit `64f9e26c` y verifica su integridad.

Sobre las caracteristicas extraidas del encoder se entrena una cabeza lineal por regresion logistica multinomial de scikit-learn, con estandarizacion de caracteristicas integrada en la cabeza, regularizacion C = 0,01 y ajuste sobre NCT-CRC-HE-100K (100.000 patches, split de entrenamiento de `tysirai/NCT-CRC-HE-Cls@v1`). La eleccion de C se realizo por balanced accuracy sobre un holdout del 10 % de ese conjunto. No se emplea RLHF, DPO ni destilacion; la receta esta fijada en `src/tysirai/packs/histo/recipes/gigapath-crc-v1.yaml`.

La interfaz es la de un grafo `tysirai`: entrada `images` (tipo imagen), salidas `cls:logits` (Tensor `(B, C)`), `cls:probs` y `cls:label`, con la correspondencia de 9 clases de NCT-CRC-HE. Los pesos de la cabeza se cargan con `tysirai.load("hf://tysirai/Prov-GigaPath-NCT-CRC@v1")`.

## Capacidades

- Clasificacion multiclase de teselas histopatologicas de colon en las 9 clases de NCT-CRC-HE (estromas, tejido adiposo, tejido linfatico, tejido mucoso, musculo, necrosis, mucosa normal, adenocarcinoma y tejido epitelial de colon).
- Inferencia por lotes (`Tensor(B, C)`), devolviendo logits, probabilidades y etiqueta predicted.
- Integracion con imagenes WSI ya troceadas en patches (la segmentacion en patches y la agregacion de nivel de slide son responsabilidad del usuario).
- No soporta texto, razonamiento, codigo, tool calling, function calling, agentes, multimodalidad texto-imagen, audio ni modo thinking.
- Capacidades multilingues: no aplica (modelo de vision pura).
- Limitaciones de alcance: es un modelo de clasificacion (no de segmentacion, deteccion ni generacion).

## Casos de uso

- **Clasificacion de patches en estudios de cribado de cancer colorrectal**: procesar lotes de teselas extraidas de WSI de biopsias colorrectales y obtener la distribucion de clases de tejido (tumor, estroma, necrosis, etc.) para caracterizar la composicion tumoral por muestra.
- **Control de calidad de pipelines de patologia digital**: usar la salida `cls:probs` para detectar patches mal segmentados o artefactos (p. ej. alta probabilidad de necrosis en zonas supuestamente tumorales) antes de alimentar modelos aguas abajo.
- **Generacion de etiquetas debiles para entrenamiento**: usar las etiquetas predichas sobre grandes repositorios de patches sin anotar como pseudoetiquetas para entrenar modelos de segmentacion o clasificacion de nivel de slide.
- **Validacion y replica de la referencia NCT-CRC-HE**: reproducir la metrica del protocolo `histo/crc@v1` sobre CRC-VAL-HE-7K con la tolerancia de fidelidad declarada (`cls:logits` atol 0.05; `cls:probs` atol 0.01) para auditar resultados de terceros.
- **Pre-seleccion de casos para revision humana**: en un flujo de investigacion, priorizar diapositivas con alta probabilidad media de adenocarcinoma para revision manual por patologo investigador, reduciendo el numero de slides a inspeccionar.
- **Investigacion comparativa de encoders histopatologicos**: usar la cabeza como sonda lineal (linear probe) reproducible sobre un encoder de referencia, para evaluar la calidad de representaciones de otros encoders de patologia bajo un protocolo identico.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (`model-index`, verificacion automatica desactivada):

| Tarea | Dataset | Revision | Split | metrica | Valor |
|---|---|---|---|---|---|
| medical/classification/multiclass | CRC-VAL-HE-7K | v1 | test | accuracy | 96,75 |
| medical/classification/multiclass | CRC-VAL-HE-7K | v1 | test | balanced_accuracy | 95,75 |
| medical/classification/multiclass | CRC-VAL-HE-7K | v1 | test | f1_macro | 95,44 |
| medical/classification/multiclass | histo/crc@v1 average (`tysirai/Histopathology-CRC-Leaderboard-results`, rev. 2026.2) | 2026.2 | no disponible | accuracy | 96,75 |
| medical/classification/multiclass | histo/crc@v1 average (`tysirai/Histopathology-CRC-Leaderboard-results`, rev. 2026.2) | 2026.2 | no disponible | balanced_accuracy | 95,75 |
| medical/classification/multiclass | histo/crc@v1 average (`tysirai/Histopathology-CRC-Leaderboard-results`, rev. 2026.2) | 2026.2 | no disponible | f1_macro | 95,44 |

La model card anade un intervalo del 95 % para balanced accuracy: 0,952 a 0,963. Fuente: *TysirAI histo-crc board 2026.2, run ac81e26e92c5143c*.

No hay benchmarks comparativos publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamano del repo es 0.0 GB (solo cabeza lineal); el encoder externo ViT-B/16 es el que consume memoria y no se cifra en la informacion proporcionada.
- GPU recomendadas: no disponibles en la model card. El encoder Prov-GigaPath es un ViT-B/16, por lo que cualquier GPU con memoria suficiente para un ViT-B/16 a float16 deberia bastar, pero no hay cifras oficiales de VRAM ni listado de GPU objetivo.
- Cabe en consumer GPU: **no determinado**; no hay datos de VRAM para confirmarlo o descartarlo. La model card solo indica que "esta pensado para GPU" y advierte que autocast a float16 en CPU era unas 10 veces mas lento que float32 (timm ViT-B/16, torch 2.15), y que kernels CPU en precision reducida han provocado `illegal instruction` en algunas CPUs (issue #403).
- Despliegue: el runtime `tysirai` con `tysirai.load("hf://tysirai/Prov-GigaPath-NCT-CRC@v1")`; requiere token de Hugging Face y aceptar las condiciones del repositorio `prov-gigapath/prov-gigapath`, que esta restringido. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplica: no es un modelo de lenguaje).
- En CPU: fijar el `dtype` del nodo `enc` a float32.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Dominio | Clases | Accuracy en CRC-VAL-HE-7K | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| `tysirai/Prov-GigaPath-NCT-CRC` | Patologia colorrectal | 9 | 96,75 (autor, no verificado) | Apache-2.0 | Cabeza en el repo; encoder en repo gated |
| Prov-GigaPath (encoder base) | Patologia general (WSI) | No aplica (fundacional) | No disponible | Apache-2.0 | Gated en Hugging Face |
| NCT-CRC-HE (clasificadores de referencia, p. ej. ResNet/VGG sobre NCT-CRC-HE-100K) | Patologia colorrectal | 9 | No disponible en la informacion | Variable | No disponible |

No se dispone en la documentacion consultada de cifras comparativas de otros clasificadores sobre CRC-VAL-HE-7K, por lo que la tabla no puede completarse con numeros. La unica comparativa defendible es refrente al propio encoder: este modelo anade una cabeza lineal de 9 clases al Prov-GigaPath congelado, con 100.000 patches de entrenamiento y sin reajuste del encoder.

## Limitaciones y advertencias

- **Uso clinico**: la model card declara explicitamente "research use only; not for diagnosis". No debe emplearse para diagnostico ni para triage clinico.
- **Sesgos**: no disponibles; no se documenta composicion demografica, de escaner, de tincion ni de centro de las diapositivas de pretraining de Prov-GigaPath ni del split de NCT-CRC-HE-100K.
- **Riesgo de alucinacion**: no aplica literalmente, pero si existe riesgo de **sobreconfianza** en `cls:probs` sobre patches fuera de dominio (tejidos no colorrectales, artefactos, tinciones no H&E). No hay estimacion de calibracion publicada.
- **Limitaciones de contexto**: la entrada es una imagen/patch; no hay informacion de resolucion de patch ni de magnificacion obligatoria en la model card (NCT-CRC-HE-100K se distribuye a 224x224 a 20x, pero no se confirma en la ficha). La agregacion a nivel de diagnostico de whole-slide no esta implementada.
- **Restricciones de licencia**: codigo y pesos declarados Apache-2.0; datos de entrenamiento CC-BY-4.0. Los pesos del encoder externo `prov-gigapath/prov-gigapath` estan bajo Apache-2.0 pero el repositorio esta **gated**: hay que aceptar sus terminos y disponer de token de Hugging Face, lo que puede afectar al despliegue en entornos cerrados o a la redistribucion en un pipeline productivo.
- **Fidelidad numerica**: las salidas del grafo se validan con tolerancias amplias (`cls:logits` atol 0.05, `cls:probs` atol 0.01), por lo que pequenas diferencias numericas entre entornos son esperadas y no indican fallo.
- **Compatibilidad de CPU**: se han reportado fallos por instruccion ilegal con kernels float16 en CPU (issue #403) y una ralentizacion de ~10x con autocast float16 frente a float32; en CPU usar float32.
- **Verificacion de benchmarks**: los resultados del `model-index` llevan `verified: false`; no estan auditados independientemente.
- **Reproducibilidad**: el modelo depende de un commit concreto del encoder (`64f9e26c...`) y de una receta fijada (`probe/1`); cambios en el repositorio externo son un riesgo de suministro.

## Enlaces

- Modelo en Hugging Face: <https://huggingface.co/tysirai/Prov-GigaPath-NCT-CRC>
- Encoder original en Hugging Face: <https://huggingface.co/prov-gigapath/prov-gigapath>
- Pesos del encoder (referenciados): <https://huggingface.co/prov-gigapath/prov-gigapath/resolve/64f9e26c15019f2d4f6d9113c6822f88bb16b01b/pytorch_model.bin>
- Codigo original Prov-GigaPath: <https://github.com/prov-gigapath/prov-gigapath>
- Paper: Xu et al., "A whole-slide foundation model for digital pathology from real-world data", *Nature*, 2024
- Conjunto de entrenamiento: `tysirai/NCT-CRC-HE-Cls@v1` (referenciado en la model card)
- Resultados del leaderboard: <https://huggingface.co/datasets/tysirai/Histopathology-CRC-Leaderboard-results/tree/2026.2>
- Dataset de evaluacion: <https://huggingface.co/datasets/tysirai/Histopathology-CRC-Leaderboard-results> (revision 2026.2)
