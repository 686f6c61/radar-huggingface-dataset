# rafisbm/chemical-customs-code

## Resumen

Chemical customs code es un clasificador de texto especializado en asignar codigos arancelarios del Sistema Armonizado (HS) a sustancias quimicas. Lo desarrolla el usuario rafisbm y se distribuye en Hugging Face bajo licencia Apache 2.0. Acepta como entrada el nombre de un quimico, su estructura en formato SMILES o ambos, y devuelve los tres codigos de seis digitos (HS 2022) mas probables, junto con los codigos de ocho digitos de la Nomenclatura Combinada de la UE (edicion 2027) y una marca de decision que indica si el primer codigo es seguro, si solo lo es la partida de cuatro digitos o si requiere revision de un experto.

El modelo se construye sobre el encoder jhu-clsp/ettin-encoder-32m (32,4 millones de parametros) combinado con un clasificador XGBoost y un componente opcional de lectura de nombres sistematicos mediante OPSIN. Su relevancia practica reside en que reduce el esfuerzo de clasificacion arancelaria en comercio internacional: sobre sustancias no vistas, acierta el primer codigo de seis digitos en el 93,0% de los casos cuando se proporciona la estructura y en el 94,2% cuando se dan nombre principal y estructura.

Es un modelo pequeno, desplegable en CPU y con inferencia local sin salida de datos, pensado para pipelines de cumplimiento aduanero y comercio exterior mas que para uso conversacional general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer tipo ModernBERT (jhu-clsp/ettin-encoder-32m) combinado con clasificador XGBoost |
| Parametros totales | 32.433.301 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos en safetensors y exportacion ONNX; no se detallan niveles de cuantizacion |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX; repo de 0,3 GB |

## Arquitectura y entrenamiento

El componente neuronal es un encoder ModernBERT de 32 millones de parametros (ettin-encoder-32m), afinado para clasificacion de texto con etiquetas correspondientes a codigos HS de seis digitos. El sistema completo combina tres vias: un lector OPSIN que convierte nombres sistematicos en estructuras quimicas, un modulo XGBoost entrenado sobre representaciones de la estructura y el nombre, y el encoder neuronal para los casos en que solo hay nombre textual. La decision final promedia o selecciona entre las vias segun la informacion disponible, y emite un indicador de seguridad (`six digits`, `heading only` o `expert`).

El entrenamiento utiliza el registro de sustancias de la Union Europea como fuente de etiquetas. Segun la model card, el conjunto de evaluacion retenido comprende 7.775 sustancias del registro de abril de 2026, con familias relacionadas (sales, isotopos, estereoisomeros, nombres compartidos) separadas para evitar fuga de datos. Se evalua tambien sobre 10.918 sustancias anadidas entre abril y octubre de 2026 y 5.994 sustancias nuevas del export del 28 de diciembre de 2026. No se detallan hiperparametros, numero exacto de tokens de entrenamiento ni si se aplico ajuste por RLHF o DPO.

## Capacidades

- Clasificacion de sustancias quimicas en codigos arancelarios de seis digitos (HS 2022), validos internacionalmente.
- Prediccion de codigos de ocho digitos de la Nomenclatura Combinada de la UE, edicion 2027.
- Entrada multimodal textual: nombre quimico, estructura SMILES o combinacion de ambos.
- Lectura de nombres sistematicos mediante OPSIN (opcional, requiere Java).
- Devolucion de los tres codigos mas probables con nivel de confianza por codigo.
- Indicador de decision de seguridad: `six digits`, `heading only` o `expert`.
- Incluye el texto oficial de cada codigo arancelario en la respuesta.
- Exportacion ONNX y soporte de text-embeddings-inference y endpoints compatibles.
- Uso directo con la libreria transformers como pipeline de text-classification (etiquetas de seis digitos, sin lectura de estructuras ni marca de seguridad).

## Casos de uso

- Clasificacion arancelaria en importacion de productos quimicos: el sistema asigna codigos HS de seis digitos a partir del nombre o la estructura de la sustancia, reduciendo el tiempo de dictamen en departamentos de comercio exterior.
- Integracion en pipelines de comercio electronico y logistica: un sistema de gestion de mercancias puede preasignar codigos arancelarios a fichas de producto y derivar a revision experta los casos marcados como `expert`.
- Cumplimiento aduanero en la UE: la prediccion de ocho digitos de la Nomenclatura Combinada 2027 facilita la preparacion de declaraciones de importacion y exportacion.
- Revision de registro de sustancias quimicas: empresas que mantienen catalogos de sustancias pueden auditar la coherencia entre nombres, estructuras y codigos arancelarios asignados.
- Investigacion en quimica computacional y regulacion: el modelo sirve como linea base reproducible para experimentos de clasificacion arancelaria con sustancias nuevas, con evaluaciones publicadas sobre tres ventanas temporales del registro UE.
- Herramientas internas de compliance sin fuga de datos: la libreria `predict.py` de la model card se ejecuta en local, sin enviar nombres o estructuras a servicios externos.
- Preclasificacion masiva de catalogos: con XGBoost y un encoder de 32 millones de parametros, el modelo puede procesar lotes de cientos o miles de sustancias en CPU sin GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados en la model card. Formato: primer codigo de seis digitos correcto / codigo correcto entre los tres primeros (en porcentaje).

| Dado | Metodo | Retenido (abril 2026) | Abril-octubre 2026 | Octubre-diciembre 2026 |
|---|---|---:|---:|---:|
| Estructura | Este modelo | 93.0 / 98.4 | 85.2 / 98.1 | 90.1 / 98.2 |
| Estructura | Receta del paper, todas las partidas | 88.8 / 96.5 | 82.7 / 97.4 | 82.4 / 95.7 |
| Estructura | Estructura conocida mas cercana | 76.8 / 90.4 | 60.1 / 83.5 | 51.2 / 73.9 |
| Estructura | Codigos mas frecuentes | 6.5 / 16.6 | 0.5 / 0.9 | 0.0 / 0.0 |
| Nombre principal | Este modelo | 91.4 / 96.8 | 87.2 / 98.2 | 85.5 / 96.6 |
| Nombre principal | Modelo lineal sobre el nombre | 85.8 / 94.2 | 78.6 / 92.5 | 69.7 / 91.0 |
| Nombre principal | Nombre conocido mas cercano | 72.7 / 87.3 | 45.4 / 65.6 | 44.3 / 71.0 |
| Nombre cotidiano | Este modelo | 73.6 / 84.3 | 86.3 / 94.0 | 85.7 / 90.8 |
| Nombre cotidiano | Modelo lineal sobre el nombre | 70.2 / 82.9 | 79.4 / 91.3 | 75.0 / 88.3 |
| Nombre cotidiano | Nombre conocido mas cercano | 63.7 / 78.7 | 57.4 / 76.5 | 57.1 / 75.3 |
| Nombre principal y estructura | Este modelo | 94.2 / 98.6 | 87.7 / 98.7 | 91.2 / 98.6 |

Segun la model card, el encoder supera al modelo lineal en 5,6 puntos (intervalo 4,9-6,3) sobre nombres principales retenidos y en 3,4 puntos (2,4-4,5) sobre nombres cotidianos retenidos. Sobre nombres cotidianos el primer codigo es practicamente un empate (-0,6, intervalo -1,7 a 0,5) y la tasa de acierto entre los tres primeros es inferior en 3,1 puntos. La modelo card senala que "seguro" corresponde aproximadamente a un 96% de acierto sobre sustancias no vistas del mismo tipo y un 91%-93% sobre sustancias anadidas posteriormente al registro.

## Requisitos de hardware

- El encoder tiene 32,4 millones de parametros y el repositorio ocupa 0,3 GB, por lo que la inferencia puede ejecutarse en CPU sin GPU dedicada.
- VRAM estimada: no disponible en la informacion proporcionada; con 0,3 GB de pesos no deberia superar 1-2 GB en memoria en precision completa.
- GPU recomendadas: no disponible. El modelo no requiere GPU para uso practico, dado su tamano.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 2 GB de memoria libre (por ejemplo GTX 1650, RTX 3060, RTX 4090) e incluso en integradas.
- Opciones de despliegue: libreria transformers (`pipeline("text-classification", ...)`), ONNX Runtime, text-embeddings-inference y endpoints compatibles; la model card usa un script `predict.py` propio con numpy, scipy, RDKit 2026.9.3, XGBoost 3.4-3.x y tokenizers.
- OPSIN opcional (py2opsin) requiere Java instalado localmente para leer nombres sistematicos.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chemical customs code (rafisbm) | 32,4 M encoder + XGBoost | no disponible | 93,0% primer codigo HS con estructura (retenido) | Apache 2.0 | Hugging Face |
| Receta del paper (molecules/31214036) | no disponible | no disponible | 88,8% primer codigo con estructura | no disponible | Paper (DOI enlazado) |
| Modelo lineal sobre el nombre | no disponible | no disponible | 85,8% con nombre principal; 70,2% con nombre cotidiano | no disponible | Referencia interna de la model card |
| jhu-clsp/ettin-encoder-32m (base) | 32 M | no disponible | 64,0% / 64,0% (antes de entrenar, nombre mas cercano) | no disponible | Hugging Face |

No se han identificado en la informacion proporcionada otros modelos comparables de clasificacion arancelaria de sustancias quimicas.

## Limitaciones y advertencias

- Toda respuesta es una sugerencia, no un dictamen vinculante; el importador sigue siendo responsable del codigo asignado.
- El proyecto no esta afiliado a la Union Europea.
- Rendimiento notablemente inferior con nombres cotidianos (nombres comunes, comerciales, INN o INCI): 73,6% de acierto del primer codigo en el conjunto retenido.
- OPSIN solo lee el 74,6% de los nombres principales y el 21,1% de los nombres cotidianos; en el resto el modelo tiene que inferir a partir de la ortografia del nombre.
- Sobre nombres cotidianos el encoder no supera claramente al modelo lineal (las intervalos de confianza incluyen el empate o el modelo lineal puede ser ligeramente mejor en top-3).
- La marca de seguro implica un 96% de acierto sobre sustancias no vistas del mismo tipo pero solo un 91%-93% sobre sustancias anadidas posteriormente al registro.
- Si se sabe que la sustancia pertenece a la partida 29, el modelo del paper original fue mejor sobre las sustancias anadidas entre abril y octubre de 2026.
- Ejemplos documentados de fallo: aspirin (devuelve 2933.39 y pide experto; bajo su nombre sistematico encuentra 2918.22) y titanium dioxide (devuelve 2825, incorrecto; el correcto es 2823).
- Idioma: solo ingles; la model card no aclara el comportamiento con nombres en otros idiomas.
- Los codigos de ocho digitos corresponden a la Nomenclatura Combinada 2027 y pueden caducar en ediciones posteriores.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero no exime de la responsabilidad legal por la clasificacion arancelaria final.

## Enlaces

- Hugging Face: https://huggingface.co/rafisbm/chemical-customs-code
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Paper de referencia: https://doi.org/10.3390/molecules31214036
- OPSIN (via py2opsin): https://pypi.org/project/py2opsin/
- RDKit: https://pypi.org/project/rdkit/
- XGBoost: https://pypi.org/project/xgboost/
- ONNX Runtime: https://pypi.org/project/onnxruntime/
