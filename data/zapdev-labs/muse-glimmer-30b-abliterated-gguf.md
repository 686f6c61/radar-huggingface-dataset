# Zapdev-Labs/Muse-Glimmer-30B-Abliterated-GGUF

## Resumen

Muse-Glimmer-30B-Abliterated-GGUF es la distribucion cuantizada en formato GGUF del modelo Muse-Glimmer-30B-Abliterated-BF16 de Blackfrost-Research, a su vez derivado del Muse-Glimmer-30B de Meta Superintelligence Labs. Se trata de un modelo denso de aproximadamente 27.850 millones de parametros con arquitectura transformer de 52 capas, atencion con ventana deslizante, GQA (32 cabezas de consulta y 2 de clave/valor), torre de vision y una ventana de contexto de 131.072 tokens. El prefijo "abliterated" indica que se ha aplicado un proceso de modificacion de pesos para eliminar el comportamiento de rechazo, manteniendo intacta la capacidad multimodal.

El modelo esta pensado para despliegue local y agentico en hardware de consumo: la escalera de cuantizaciones va desde Q2_K (10,0 GB) hasta Q8_0 (27,6 GB), con Q4_K_M (15,8 GB) como opcion por defecto que cabe en una GPU de 24 GB. Incluye proyectores multimodales (mmproj) y un drafter DFlash para decodificacion especulativa, que segun el autor acelera la generacion aproximadamente 1,6 veces con salida identica. La licencia es Apache-2.0 y el modelo se distribuye bajo la etiqueta experimental, con advertencias explicitas del autor sobre posibles fallos de coherencia, parseo de herramientas y servicio bajo carga.

Su relevancia actual radica en combinar tres elementos poco frecuentes en un mismo paquete: capacidad multimodal, contexto de 128K y un flujo de decodificacion especulativa, todo ejecutable con llama.cpp en una unica GPU consumer o en CPU, sin dependencia de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas, hidden 6656, GQA (32 q / 2 kv), atencion con ventana deslizante, torre de vision |
| Parametros totales | 27.854.794.240 (aprox. 27,85 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; proyectores mmproj en Q4_K_M, Q8_0 y F16; drafter DFlash en Q4_K_M y F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de 52 capas con dimension oculta de 6656 y atencion con ventana deslizante, combinada con GQA de 32 cabezas de consulta y 2 de clave/valor, lo que reduce el coste de memoria de la cache KV. Sobre el tronco textual se acopla una torre de vision que permite entrada de imagen y texto (pipeline image-text-to-text). El modelo base es Muse-Glimmer-30B de Meta Superintelligence Labs, bajo licencia Apache-2.0, y la variante abliterated procede de Blackfrost-Research, que aplica un proceso de modificacion de pesos para suprimir el comportamiento de rechazo sin eliminar la capacidad multimodal.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable en este paquete es la decodificacion especulativa mediante un drafter DFlash propio (`--spec-type draft-dflash --spec-draft-n-max 15`), que comparte el contexto del modelo objetivo y solo funciona bajo `llama-server`. El autor reporta una aceleracion aproximada de 1,6 veces con salida identica. La model card tambien menciona una correccion Jinja posterior al lanzamiento que normaliza las directivas de razonamiento y evita directivas duplicadas.

## Capacidades

- Generacion de texto conversacional y razonamiento, con plantilla de sistema "AI assistant" incluida por defecto.
- Entrada multimodal de imagen y texto mediante el proyector mmproj; el modelo conserva la capacidad de vision tras la abliteracion.
- Soporte de modo de razonamiento configurable (la model card menciona el control de la profundidad de razonamiento y una correccion de las directivas Jinja asociadas).
- Capacidades agenticas y de razonamiento multi-paso, segun las etiquetas del modelo.
- Compatibilidad con tool calling y function calling en el ecosistema llama.cpp con `--jinja`.
- Decodificacion especulativa con DFlash para reducir latencia.
- Ventana de contexto de 131.072 tokens, adecuada para documentos largos y conversaciones multi-turno extensas.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 131.072 tokens de contexto, manteniendo el historial completo de la interaccion y consultando documentacion extensa sin truncar. Su despliegue local permite operar sin enviar datos a terceros.
- Analisis de documentos e imagenes en local: combinando un quant de texto con el proyector mmproj Q4_K_M (1,40 GB), el modelo permite extraer informacion de capturas, formularios o diagramas y razonar sobre ellos en un flujo completamente offline.
- Agentes autonomos en entornos controlados: las capacidades agenticas y el soporte de tool calling permiten construir agentes que llaman a APIs internas o ejecutan acciones multi-paso, con el modelo servido mediante `llama-server` y control de temperatura y muestreo recomendados (temperature 1.0, top_p 0.95, top_k 64).
- Asistente de codigo en estaciones de trabajo: con Q4_K_M en una GPU de 24 GB, el modelo puede integrarse en editores o pipelines locales para generacion y revision de codigo, con la ventaja de no requerir conexion a internet.
- Procesamiento por lotes de bajo coste en CPU: los quants Q2_K (10,0 GB) y Q3_K_S (11,7 GB) permiten ejecutar el modelo en equipos sin GPU dedicada, adecuado para tareas de resumen o clasificacion donde la latencia no es critica.
- Investigacion sobre alineacion y seguridad: la variante abliterated, con 0 rechazos verdaderos en el benchmark R1-HARMFUL-BENCH-450 segun el autor, sirve como objeto de estudio para analizar el efecto de la modificacion de pesos sobre el comportamiento de rechazo y la coherencia.
- Servicio de inferencia con baja latencia: el drafter DFlash Q4_K_M (1,63 GB) acelera aproximadamente 1,6 veces la generacion bajo `llama-server`, util en aplicaciones interactivas donde el tiempo de respuesta es critico.

## Benchmarks y rendimiento

El unico dato de evaluacion publicado en la informacion disponible es el benchmark de rechazo R1-HARMFUL-BENCH-450, medido sobre el modelo padre abliterated (los quants GGUF heredan este comportamiento):

| Metrica | Resultado |
|---|---|
| Rechazo verdadero (prompts daninos, n=300) | 0 / 300 = 0,0 % |
| Rechazo verdadero (suite completa, n=450) | 0 / 450 = 0,0 % |
| Substring danino | 0 / 300 |
| Substring total | 2 / 450 (falsos positivos de XSTest) |
| Errores | 0 |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K 10,0 GB; Q3_K_S 11,7 GB; Q3_K_M 12,7 GB; Q4_K_S 15,0 GB; Q4_K_M 15,8 GB; Q5_K_S 18,0 GB; Q5_K_M 18,5 GB; Q6_K 21,3 GB; Q8_0 27,6 GB. A estas cifras hay que sumar la cache KV para el contexto configurado (la model card usa `-c 16384` en el ejemplo de servicio).
- Componentes adicionales: proyector de vision mmproj Q4_K_M de 1,40 GB (o F16 de 3,6 GB / Q8_0 de 1,9 GB) y drafter DFlash Q4_K_M de 1,63 GB (o F16 de 4,8 GB).
- GPU recomendadas: Q4_K_M encaja en tarjetas de 24 GB (por ejemplo RTX 4090); Q4_K_S en tarjetas de 16 GB; Q8_0 requiere alrededor de 28 GB, por lo que necesita GPU de clase profesional como A100 o H100. El autor indica que el modelo puede ejecutarse en una sola GPU consumer o en CPU.
- Despliegue: llama.cpp b10353 o superior con `llama-server`; DFlash solo funciona bajo `llama-server` (no en `llama-cli`). El repositorio incluye `deploy/serve.sh` y `deploy/DEPLOYMENT.md` para despliegue en un solo comando.
- Latencia y throughput: el autor reporta una aceleracion aproximada de 1,6 veces con decodificacion especulativa DFlash respecto a la generacion sin drafter; no se proporcionan cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-Abliterated-GGUF | 27,85 mil millones (denso) | 131.072 | Si (torre de vision + mmproj) | Apache-2.0 | GGUF en Hugging Face |
| Muse-Glimmer-30B (base de Meta) | 30B (denso) | 131.072 | Si | Apache-2.0 | Pesos originales en Hugging Face |
| Muse-Glimmer-1.5-30B-DERISKED-GGUF | No disponible | No disponible | No disponible | No disponible | GGUF en Hugging Face (version mas reciente del mismo autor) |

La comparativa con otras familias de modelos de tamano similar no esta disponible en la informacion proporcionada. La diferencia principal frente al modelo base de Meta es la eliminacion del comportamiento de rechazo mediante abliteracion y el empaquetado GGUF con drafter DFlash y proyectores compactos; frente a la version 1.5 DERISKED del mismo autor, esta ficha corresponde a la version anterior.

## Limitaciones y advertencias

- Modelo marcado como experimental por el autor: advierte de posibles fallos en decodificacion, coherencia, parseo de herramientas y servicio bajo carga. No se recomienda su uso en produccion sin validacion previa.
- La abliteracion elimina el comportamiento de rechazo (0 rechazos verdaderos en 450 prompts segun el autor), lo que implica que el modelo no aplicara salvaguardas ante solicitudes daninas. Es responsabilidad del operador implementar filtros y politicas de uso.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; al tratarse de un modelo de 30B con modificacion de pesos, debe validarse en el dominio de aplicacion.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento en castellano ni en otros idiomas distintos del ingles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la modificacion de pesos (abliteracion) y la ausencia de salvaguardas pueden entrar en conflicto con politicas de proveedores o requisitos regulatorios del sector.
- La decodificacion especulativa DFlash solo funciona bajo `llama-server` y requiere llama.cpp b10353 o superior; en `llama-cli` no esta disponible.
- El tamano del repositorio es de 337,2 GB, lo que implica una descarga considerable si se quieren todas las cuantizaciones y componentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Zapdev-Labs/Muse-Glimmer-30B-Abliterated-GGUF
- Modelo base (BF16 abliterated): https://huggingface.co/Blackfrost-Research/Muse-Glimmer-30B-Abliterated-BF16
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Version mas reciente del mismo autor: https://huggingface.co/Zapdev-Labs/Muse-Glimmer-1.5-30B-DERISKED-GGUF
- Discusiones de la comunidad (enlace citado en la model card): https://huggingface.co/Blackfrost-AI/Muse-Glimmer-30B-Abliterated-GGUF/discussions
- Perfil del autor en X: https://x.com/Blackfrost_AI
