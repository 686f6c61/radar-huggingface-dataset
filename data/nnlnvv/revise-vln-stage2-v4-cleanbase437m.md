# nnlnvv/revise-vln-stage2-v4-cleanbase437m

## Resumen

Revise-VLN es un conjunto de pesos de inferencia en dispositivo ("on-device") para un sistema de revision de instrucciones y mapeo semantico-topologico incremental en tareas de navegacion guiada por lenguaje (Vision-and-Language Navigation, VLN). Lo publica el usuario nnlnvv en Hugging Face y se integra como complemento ("plug-in") del repositorio VLN-team/Long-term-memory-semantic-reconstruction (rama main).

El paquete agrupa tres modulos con un total aproximado de 437,4 millones de parametros y unos 1,68 GB en disco: un reranker geolocalizado K2 basado en DeBERTa-v3-base (188,7 M parametros) que puntua las 20 rutas candidatas, una cabeza de absteccion open-set de 164 parametros que calibra la fiabilidad del inicio y del objetivo, y un generador FLAN-T5-Base entrenado desde cero (247,6 M parametros) que produce correcciones quirurgicas de la direccion inicial. No requiere ningun LLM en la nube.

Su relevancia actual reside en que el sistema opera sobre mapas incrementales en vivo que arrancan al 0 % y crecen de forma continua, con resultados medidos sobre LightNav-0.5 en R2R-CE (val_unseen, 1.839 episodios): el modelo eleva la tasa de exito (SR) de 75,97 % a 77,05 % (+1,09 pp) con un 100 % de episodios sin deriva (KEEP 1.473/1.473).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modular: reranker DeBERTa-v3-base + cabeza open-set de 164 parametros + generador FLAN-T5-Base |
| Parametros totales | ~437,4 M (188,7 M + 164 + 247,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El autor documenta configuracion `Q5+` en los benchmarks; no se detallan otros formatos |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | ~1,7 GB |
| Fecha de publicacion | 21 de diciembre de 2026 |
| Ultima actualizacion | 23 de diciembre de 2026 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El sistema es un "plug-in" de dos etapas con cuatro componentes. En la etapa 2 actuan tres modulos entrenados: (1) `k2_reranker_best_hit_geo`, un DeBERTa-v3-base congelado con puntuacion set-aware y geo-reranking que ordena las Top-20 rutas candidatas ciegas sobre mapas de texto puro `pure_text_topo_v2.1`; (2) `k2_openset_v1`, una cabeza de absteccion open-set de doble granularidad con 164 parametros que emite probabilidades calibradas `p_start_reliable` y `p_goal_reliable` para mapas parciales o incompletos (0 % → 100 %); y (3) `clean_flan_t5_base_best`, un FLAN-T5-Base entrenado desde cero que genera correcciones quirurgicas de preparacion ("pure-prepend") de la direccion inicial (correcciones `C1`).

La etapa 4 (`Nav-Verify@t0`) es de caja negra y no anade parametros: consulta el navegador VLN congelado en el paso t=0. La supervision de entrenamiento esta fuertemente dominada por correcciones de direccion inicial (`C1`), con muy pocos ejemplos efectivos de aclaracion intermedia/tardia (`C2`). No se documenta el numero exacto de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Revision de instrucciones de navegacion en entornos 3D simulados (VLN-CE, RVLN).
- Reranking de rutas candidatas (Top-20) sobre representaciones texturisticas de topologia semantica.
- Absteccion calibrada open-set: estima si el inicio o el objetivo son fiables segun la cobertura del mapa incremental (0 % → 100 %).
- Generacion de correcciones quirurgicas de direccion inicial en formato "pure-prepend" con FLAN-T5-Base.
- Mapeo semantico-topologico incremental en linea durante la navegacion.
- Verificacion en t=0 (`Nav-Verify@t0`) por consulta al navegador VLN congelado, sin parametros adicionales.
- No se documentan capacidades de tool calling, agentes, vision directa, audio ni modo "thinking".

## Casos de uso

- Navegacion robotica indoor con instrucciones en lenguaje natural: el plug-in corrige la direccion inicial antes de que el navegador ejecute la trayectoria, reduciendo el error de navegacion (NE) en 0,208 m en experimentos R2R-CE.
- Mapas parciales en robots con sensado incremental: la cabeza `K2_openset_v1` decide cuando el mapa ya es fiable para revisar la instruccion, evitando correcciones prematuras sobre mapas al 0 %.
- Sistemas de desambiguacion de rutas ciegas: el reranker puntua 20 candidatos generados por el navegador y selecciona el mas coherente con la instruccion y la topologia textual.
- Integracion en pipelines de investigacion VLN: sustituye a un LLM en la nube con 437 M de parametros on-device, lo que permite experimentos reproducibles sin coste de API.
- Validacion de alineacion inicio-jefe de trayectoria: permite verificar en t=0 si la direccion de salida concuerda con la instruccion, con 100 % de episodios KEEP (1.473/1.473 sin deriva) en las pruebas publicadas.
- Evaluacion comparativa de navegadores VLN: el bloque de caja negra `Nav-Verify@t0` puede conectarse a cualquier navegador congelado para cuantificar ganancias de revision sin reentrenar.

## Benchmarks y rendimiento

Los datos provienen de la model card y usan `LightNav-0.5` (pinhole monocular) en R2R-CE sin ajuste en `val_unseen`.

**Mapeo incremental en vivo (Stage 2-v5-Online437M, Q5+, fix1=OFF)**

| Conjunto | N | SR antes → despues | SPL | NE | Ventana | KEEP |
|---|---:|---|---|---|---|---|
| R2R-CE val_unseen, 11 escenas | 1.839 | 75,97 % → 77,05 % (+1,09 pp, p=0,0286) | 70,49 % → 71,88 % (+1,39 pp) | 3,221 → 3,013 m | 8W-2T-1L | 1.473/1.473 (100 %) |
| 7 escenas ciegas selladas | 1.173 | 74,17 % → 75,36 % (+1,19 pp, p=0,0595) | +1,48 pp | -0,274 m | 6W-1T-0L | No disponible |
| train_dev, 6 escenas no vistas | 1.285 | 88,40 % → 89,18 % (+0,78 pp) | +1,29 pp | No disponible | 6W-0T-0L | No disponible |

**Referencia con mapa completo (Stage 2-v4-CleanBase437M, 100 % mapa)**

| Conjunto | N | SR antes → despues | SPL | Escenas selladas |
|---|---:|---|---|---|
| R2R-CE val_unseen, 11 escenas | 1.839 | 75,75 % → 77,71 % (+1,96 pp, p=0,0030) | 69,91 % → 72,60 % (+2,69 pp) | 73,91 % → 76,64 % (+2,73 pp, p=0,0011) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks de texto general.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los 437 M parametros permiten inferencia en GPU consumer siempre que el marco de VLN subyacente quepa. El autor valida los resultados con configuracion `Q5+`.
- GPU recomendadas: no disponibles en la model card; el autor no documenta GPUs concretas.
- Cabe en GPU consumer: previsiblemente si (modelo pequeno), aunque la model card no lo confirma.
- Despliegue: el modelo se integra como plug-in en `VLN-team/Long-term-memory-semantic-reconstruction`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se describen modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los ejemplos de entrenamiento estan dominados por correcciones de direccion inicial (`C1`); las de clarificacion intermedia/tardia (`C2`) son escasas.
- `clean_flan_t5_base_best` practicamente no inserta landmarks espaciales intermedios o tardios (la tasa `adds_noun=True` es cercana a cero).
- Casi toda la ganancia en vivo proviene de correcciones de apertura (`C1`) verificadas por `Nav-Verify@t0`.
- La base `LightNav-0.5` ya rinde entre 79 % y 89 % de SR con la direccion inicial alineada (ratio Pass:Fail ~8,3:1), por lo que anadir texto en medio o al final de la ruta tiende a alterar el ritmo de paso y la dinamica de la trayectoria.
- No se ha documentado analisis de sesgos, ni evaluacion multilingue, ni numero de tokens de contexto.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar la documentacion del repositorio base y de los modelos subyacentes (DeBERTa-v3, FLAN-T5).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el modelo se publico el 21 de diciembre de 2026, dos dias antes de la ultima actualizacion.

## Enlaces

- Hugging Face: https://huggingface.co/nnlnvv/revise-vln-stage2-v4-cleanbase437m
- Repositorio base del plug-in: https://github.com/VLN-team/Long-term-memory-semantic-reconstruction (rama `main`)
- Benchmarks de referencia: `LightNav-0.5` y el conjunto `R2R-CE` (`val_unseen`, `train_dev`)
- No se proporcionan enlaces a papers, blogs ni demos en la informacion disponible.
