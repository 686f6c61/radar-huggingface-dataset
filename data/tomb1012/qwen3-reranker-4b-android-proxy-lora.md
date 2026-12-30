# tomb1012/qwen3-reranker-4b-android-proxy-lora

## Resumen

`tomb1012/qwen3-reranker-4b-android-proxy-lora` es un adaptador LoRA de PEFT sobre el modelo base `Qwen/Qwen3-Reranker-4B`, publicado por el usuario tomb1012 el 30 de diciembre de 2026. Su proposito es clasificar expedientes estaticos de APK Android (resumen de manifiesto, perfil del binario nativo y funciones Java y C/Go descompiladas de mayor atencion) como SDK de proxy residencial encubierto frente a aplicaciones benignas con mucho trafico de red.

El adaptador se ha entrenado con 1.124 APK etiquetados (580 proxies repartidos en 69 familias de SDK y 544 APK limpios, de negativos duros y de malware no proxy), agrupados por componentes conexas para evitar fugas por clones refirmados. Incorpora aumento por borrado de cabeceras (header-dropout) para que las predicciones se apoyen en codigo descompilado y no en nombres de paquete o permisos.

Es relevante porque aborda un problema concreto del analisis de seguridad movil: distinguir proxies residenciales encubiertos de falsos positivos habituales (stubs de empaquetadores como Ijiami, 360 Jiagu, Bangcle o Legu, CDN de video P2P, clientes Tor salientes, VPN independientes, etc.). El adaptador ocupa 0,1 GB en el repositorio y mantiene la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre transformer decoder Qwen3 (Qwen/Qwen3-Reranker-4B) |
| Parametros totales | No disponible en el adaptador; el modelo base se denomina Qwen3-Reranker-4B (4.000 millones de parametros segun nomenclatura, dato no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador entrenado en bf16: `r=16`, `lora_alpha=32`) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con configuracion PEFT (libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con `lora_alpha=32` y precision bf16 aplicado sobre los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` de `Qwen/Qwen3-Reranker-4B`. El modelo base es un reranker de Qwen3 que se utiliza en modo generativo: se construye una instruccion (Instruct), una consulta (Query) y un documento (Document, el expediente del APK), y se compara la probabilidad asignada a los tokens "yes" y "no" para obtener una puntuacion.

El corpus de entrenamiento consta de 1.124 APK etiquetados: 580 proxies residenciales de 69 familias de SDK y 544 APK limpios, negativos duros y malware no proxy. Los ejemplos se agruparon por componentes conexas (`cc_group_id` a partir de certificado de firma, nombre de paquete y hash del bundle DEX) para evitar que clones refirmados apareciesen a la vez en entrenamiento y evaluacion. Se aplico aumento por borrado de cabeceras: 50 % de expedientes completos, 35 % solo codigo sin manifiesto ni nombres de fichero y 15 % con cabecera neutra ficticia mas codigo, de modo que el adaptador aprenda de las funciones descompiladas y no de indicios superficiales. En la version 4.2 se amplio la cobertura de negativos duros excluyendo explicitamente stubs de empaquetadores comerciales (Ijiami, 360 Jiagu, Bangcle, Legu), CDN de video P2P (ByteFog, ForceTV, TVBus, AceStream, SwarmCloud, gomobile TorrServer), clientes Tor salientes (`arti`), caches de streaming en localhost, trampolines de hook nativos de ShadowHook (`*_proxy`), networking estandar Ktor/libcurl y clientes VPN, bonding de enlaces o anti-DPI (WireGuard, Blokada, `tun2socks`, ByeDPI, `quic-go`).

## Capacidades

- Clasificacion binaria de expedientes estaticos de APK Android en la tarea especifica de deteccion de proxies residenciales encubiertos frente a falsos positivos.
- Puntuacion tipo reranker: compara los tokens "yes" y "no" condicionados a una instruccion y una consulta, lo que permite umbrales de alerta y colas de revision.
- Funcionamiento en modo solo codigo: la evaluacion incluye una variante sin manifiesto (Code-Only) con AUROC identico al expediente completo, lo que indica robustez frente al borrado de cabeceras.
- Integracion mediante PEFT: se carga sobre el modelo base con `PeftModel.from_pretrained`.
- No es un modelo de proposito general: no se documentan capacidades de generacion libre, razonamiento abierto, tool calling, agentes, vision, audio ni multilinguismo.

## Casos de uso

- **Triaje en tiendas de aplicaciones o plataformas de distribucion de APK:** puntuar cada APK con el adaptador y enviar a cola de revision manual los que superen el umbral 0,50; con el umbral 0,90 se obtienen alertas automaticas con cero falsos positivos en la evaluacion publicada.
- **Analisis de seguridad movil en empresas (BYOD):** escanear aplicaciones internas y de terceros para detectar SDK de monetizacion de ancho de banda antes de permitir su despliegue en dispositivos corporativos.
- **Investigacion de fraude publicitario y trafico de red:** identificar familias de SDK que convierten dispositivos en nodos de salida de proxys residenciales, usando el dataset companero de embeddings a nivel de funcion (`tomb1012/android-residential-proxy-embeddings`).
- **Pipelines de analisis estatico automatizado:** el modelo consume la salida de un analizador estatico (manifiesto, perfil binario y funciones de mayor atencion) y devuelve una puntuacion; encaja como etapa de clasificacion dentro de un flujo CI/CD de revision de binarios.
- **Reduccion de falsos positivos en reglas heuristicas:** el adaptador esta entrenado para responder "no" ante empaquetadores, CDN de video P2P, clientes Tor salientes, VPN independientes y trampolines de hook, casos que suelen disparar alertas falsas en detectores basados en cadenas o permisos.
- **Investigacion academica sobre deteccion de malware y abuso de red:** el adaptador y su dataset companero sirven como linea base reproducible con particionado por componentes conexas para evitar fugas por clones refirmados.
- **Analisis forense de paquetes sospechosos:** ante un APK confiscado o reportado, el modelo clasifica el expediente y distingue un proxy residencial de un cliente VPN legitimo o de un stub de proteccion de codigo.

## Benchmarks y rendimiento

Resultados publicados por el autor en un holdout equilibrado 2x2 de 159 APK estrictamente no vistos (39 proxies moviles, 45 apps moviles limpias, 25 proxies de TV-box, 50 apps de TV-box limpias), con umbrales fijados de antemano:

| Particion (159 APK no vistos) | Proxies / Limpios | AUROC combinado | Auto-alerta (>= 0,90) | Cola de revision (>= 0,50) |
|---|---:|---:|---|---|
| Solo movil | 39 / 45 | 0,863 | 53,8 % recall (21/39), 0 FP (100 % precision) | 71,8 % recall (28/39), 1 FP (96,6 % precision) |
| Todos los 159 APK | 64 / 95 | 0,864 | 43,8 % recall (28/64), 0 FP (100 % precision) | 59,4 % recall (38/64), 2 FP (95,0 % precision) |
| Todos los 159 APK (solo codigo, sin manifiesto) | 64 / 95 | 0,864 | 40,6 % recall (26/64), 0 FP (100 % precision) | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada:** no disponible en la model card; al tratarse de un adaptador sobre un modelo base de 4.000 millones de parametros, la inferencia en bf16 ronda los 8-10 GB de VRAM (estimacion habitual para esa clase de tamano, no publicada por el autor).
- **GPU recomendadas:** no publicadas; por tamano del modelo base cabria en GPU de datacenter (A100, H100) y, en bf16 o cuantizacion, en tarjetas de consumo de VRAM alta como RTX 4090 o RTX 3090 (estimacion, no verificada).
- **GPU de consumo:** el adaptador en si ocupa 0,1 GB, pero el modelo base cargado en bf16 requiere mas memoria que una GPU de 8 GB convencional; no hay datos oficiales de requisitos.
- **Opciones de despliegue:** carga mediante `transformers` + `peft` (ejemplo de quickstart publicado). No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI; el adaptador esta en formato PEFT safetensors, no en GGUF.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tomb1012/qwen3-reranker-4b-android-proxy-lora | LoRA sobre base de 4B (nominal) | No disponible | Clasificacion de APK (proxy residencial) | Apache 2.0 | Hugging Face, 0 descargas al momento de la ficha |
| Qwen/Qwen3-Reranker-4B | Base de 4B (nominal) | No disponible | Reranking generico | Apache 2.0 | Hugging Face |
| tomb1012/android-residential-proxy-embeddings | No aplica (dataset) | No disponible | Embeddings a nivel de funcion para la misma tarea | No disponible | Hugging Face (dataset) |

No se dispone de otros modelos comparables publicados en la informacion proporcionada.

## Limitaciones y advertencias

- **Modelo muy especifico:** solo clasifica proxys residenciales en expedientes de APK Android; fuera de esa tarea no debe usarse como modelo de proposito general.
- **Recall moderado en auto-alerta:** con umbral 0,90 solo se detecta el 43,8 % de proxies en la particion global y el 53,8 % en movil; el resto pasa a la cola de revision (59,4 % global) o queda por debajo del umbral.
- **Idiomas no documentados:** la model card no indica idiomas soportados; la instruccion y la consulta estan en ingles.
- **Dependencia de un analizador estatico externo:** el rendimiento depende de la calidad del expediente (manifiesto, perfil binario y funciones de mayor atencion) que alimente al modelo.
- **Posibles falsos negativos en SDK no representados:** el entrenamiento cubre 69 familias de SDK; familias nuevas o tecnicas no vistas pueden escapar a la deteccion.
- **Licencia Apache 2.0 sin restricciones comerciales explicitas**, heredada del modelo base; no se documentan terminos adicionales del autor.
- **Sin datos de sesgo, alucinacion ni contexto maximo** en la informacion proporcionada; al ser un clasificador generativo "yes/no", el riesgo de alucinacion se limita a respuestas fuera del conjunto esperado, sin cuantificar.
- **Exposicion minima en la comunidad:** 0 descargas y 0 likes al momento de la ficha; no hay validacion independiente de los resultados publicados.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/tomb1012/qwen3-reranker-4b-android-proxy-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-4B
- Dataset companero: https://huggingface.co/datasets/tomb1012/android-residential-proxy-embeddings
