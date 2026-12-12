# Plus-Ten/GLM-5.3-MXFP4-FP8-TP4

## Resumen

GLM-5.3-MXFP4-FP8-TP4 es un artefacto de empaquetado del modelo GLM-5.3 de Z.ai, publicado por Plus-Ten. No se trata de un modelo nuevo ni de una cuantizacion adicional: son los pesos oficiales de GLM-5.3 divididos en cuatro particiones iguales, una por cada rango de un motor con tensor-parallel de grado 4. La idea es servir el modelo completo en cuatro nodos DGX Spark (GB10, 128 GB cada uno) mediante el motor PlusTen-AI/GLM-5.3-TP4.

El problema que resuelve es de despliegue: el checkpoint oficial en FP8 ocupa 755,6 GB y no cabe en cuatro maquinas de 128 GB. Al mantener los expertos enrutados en MXFP4 (procedentes de la cuantizacion de OneNexus, hecha con AMD Quark) y el resto en FP8/BF16/F32, el modelo completo baja a 411,2 GB, es decir 96,1 GiB por rango. Ningun tensor se recuantiza aqui: cada fichero contiene cortes de bytes de tensores ya publicados.

La relevancia es practica: permite ejecutar un modelo MoE de gran tamano en hardware de escritorio de gama alta distribuido, sin necesidad de un nodo unico con memoria unificada masiva. La contrapartida es que cada carpeta de rango, por si sola, no es un checkpoint cargable por software generico; hace falta el motor especifico o recomponer los tensores con la herramienta incluida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa (tag `glm_moe_dsa`), capa MTP incluida |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE, numero de expertos activos no indicado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (e2m1, escala e8m0 por grupo de 32) en expertos enrutados; FP8 (e4m3 con escalas por bloque), BF16 y F32 en el resto |
| Idiomas soportados | en, zh |
| Licencia | glm-5.3 (licencia propia de Z.ai, etiquetada como `other`) |
| Formato de pesos | safetensors (89 ficheros por rango, 359 en total) |

## Arquitectura y entrenamiento

La arquitectura subyacente es GLM-5.3 de Z.ai, un transformer con mezcla de expertos (MoE) y atencion dispersa, segun la etiqueta `glm_moe_dsa`. El checkpoint incluye una capa MTP (multi-token prediction) que actua como drafter interno del propio modelo; sus 256 expertos enrutados (1.536 tensores) se han convertido a MXFP4 con la regla de pesos de AMD Quark (e2m1, grupos de 32 a lo largo de K, escala e8m0, redondeo half to even) mediante la herramienta `tools/mtp_mxfp4.py` del repositorio del motor. Segun la model card, la precision de esos expertos solo afecta a los borradores, no a la salida final, porque el modelo verifica cada borrador.

No se detallan en la informacion disponible los datos de entrenamiento (numero de tokens, composicion del dataset) ni si hubo RLHF o DPO; esa informacion corresponderia a la model card de zai-org/GLM-5.3, que no se ha proporcionado. La innovacion tecnica de este repositorio es el particionado: cada tensor se corta a lo largo de una dimension en cuatro partes iguales o se replica entero en cada rango (`d0`, `d1`, `rep`, `segr`). La atencion reparte 16 de las 64 cabezas por rango (q_b, kv_b, o), un cuarto de las salidas de q_a, las filas latentes de kv_a y el wq_b del indexer; los expertos enrutados y compartidos reparten un cuarto del intermedio de cada experto (512 de 2.048 filas/columnas); embedding y lm_head reparten 38.720 de las 154.880 filas de vocabulario. Las normas y tensores pequenos se replican enteros. No se transforma ningun valor: los bytes son rebanadas de los tensores almacenados, escalas incluidas.

## Capacidades

- Generacion de texto en ingles y chino, con pipeline `text-generation`.
- Razonamiento y decodificacion especulativa mediante la capa MTP integrada en el checkpoint.
- Mezcla de expertos con enrutamiento disperso, lo que permite activar solo una fraccion de los parametros por token.
- Capacidades de codigo y matematicas: no se documentan explicitamente en la informacion disponible, pero son esperables en un modelo de esta familia; no se aportan datos que lo confirmen.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline es solo de texto.
- Capacidad multilingue limitada a en y zh segun los metadatos.

## Casos de uso

- Despliegue distribuido en cuatro DGX Spark: cada nodo mantiene una carpeta de rango en la misma ruta y `serve.local.toml` apunta a ella; ningun nodo necesita las partes de los demas y no hay trafico de pesos entre nodos durante la carga.
- Investigacion en inferencia tensor-parallel de grado 4: sirve como referencia reproducible para estudiar el reparto de atencion, expertos y vocabulario entre rangos con precision mixta.
- Servicio de generacion de texto en ingles y chino sobre hardware de escritorio de gama alta: el modelo completo en 411,2 GB cabe en cuatro GB10 de 128 GB, algo imposible con el checkpoint FP8 oficial de 755,6 GB.
- Verificacion de integridad de checkpoints cuantizados: los ficheros `SHA256SUMS`, `unsplit.tsv` y `rank.json` permiten auditar cada tensor, su origen, su regla de corte y el sha256 de los bytes sin dividir.
- Reproduccion de la cuantizacion MXFP4 de los expertos: la carpeta `mtp-mxfp4` y la herramienta `tools/mtp_mxfp4.py` permiten regenerar y comparar los bytes con la funcion de Quark.
- Entornos de evaluacion de decodificacion especulativa: la capa MTP en MXFP4 permite medir el impacto de la precision del drafter en la tasa de aceptacion sin alterar la salida del modelo.
- Pipeline de reempaquetado: `pack_tp4.py --merge` recompone los tensores sin dividir para alimentar otros motores de inferencia que no soporten este particionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona que el repositorio del motor incluye "las cifras medidas", pero no se proporcionan en los datos facilitados.

## Requisitos de hardware

- VRAM/memoria estimada: 96,1 GiB por rango (103.185.901.820 bytes por carpeta), 411,2 GB en total para el modelo completo.
- Hardware objetivo: cuatro nodos DGX Spark con GB10 de 128 GB cada uno, un rango por nodo.
- No cabe en una GPU de consumo individual (RTX 4090, 24 GB) ni en una unica GPU de datacenter convencional; requiere el conjunto de cuatro nodos o un nodo con memoria unificada superior a 412 GB.
- Despliegue: motor PlusTen-AI/GLM-5.3-TP4 con tensor-parallel de grado 4; cada carpeta de rango no es cargable por software generico.
- Alternativa: recomponer los tensores con `python3 tools/pack_tp4.py --merge rank0 rank1 rank2 rank3 <out dir>` y usar otro motor, siempre que soporte la mezcla MXFP4/FP8 resultante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-MXFP4-FP8-TP4 (este) | no disponible | no disponible | MXFP4 + FP8 + BF16/F32, particionado TP4 | glm-5.3 | Hugging Face, 417,8 GB |
| zai-org/GLM-5.3 (oficial) | no disponible | no disponible | FP8 oficial, 755,6 GB | glm-5.3 | Hugging Face |
| OneNexus/GLM-5.3-MXFP4 | no disponible | no disponible | MXFP4 en expertos enrutados, MTP en BF16 | glm-5.3 | Hugging Face |

La comparativa se limita a los tres artefactos citados en la model card; no se dispone de datos de rendimiento ni de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Cada carpeta de rango no es un checkpoint cargable por software generico; solo funciona con el motor PlusTen-AI/GLM-5.3-TP4 o tras recomponer los tensores con `pack_tp4.py --merge`.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano.
- No se documentan sesgos, riesgos de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- La licencia glm-5.3 es propia de Z.ai y esta etiquetada como `other`; hay que revisar el fichero `LICENSE` de cada carpeta de rango antes de cualquier uso comercial.
- La capa MTP se ha cuantizado a MXFP4 con una herramienta propia; aunque la model card afirma que los bytes coinciden con la funcion de Quark, conviene verificar los sha256 registrados en `mtp.json`.
- El modelo base GLM-5.3 no se describe en detalle en la informacion proporcionada (parametros, contexto, datos de entrenamiento); cualquier decision de produccion deberia consultar la model card oficial de zai-org.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Plus-Ten/GLM-5.3-MXFP4-FP8-TP4
- Modelo base oficial: https://huggingface.co/zai-org/GLM-5.3
- Cuantizacion MXFP4 de referencia: https://huggingface.co/OneNexus/GLM-5.3-MXFP4
- Motor de inferencia: https://github.com/PlusTen-AI/GLM-5.3-TP4
- Licencia: https://huggingface.co/Plus-Ten/GLM-5.3-MXFP4-FP8-TP4/blob/main/rank0/LICENSE
- Organizacion Z.ai: https://huggingface.co/zai-org
- Organizacion OneNexus: https://huggingface.co/OneNexus
