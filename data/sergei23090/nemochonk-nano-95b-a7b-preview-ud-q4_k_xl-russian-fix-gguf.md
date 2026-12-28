# sergei23090/NemoChonk-Nano-95B-A7B-Preview-UD-Q4_K_XL-Russian-Fix-GGUF

## Resumen
NemoChonk Nano 95B A7B Preview es un modelo de lenguaje mixto de tipo Mixture of Experts (MoE) con 95.192.439.439 parametros totales y aproximadamente 7.000 millones de parametros activos por token, desarrollado por Mistral AI. Esta ficha se refiere concretamente a una cuantizacion GGUF derivada de la version UD-Q4_K_XL publicada por Unsloth, a la que el autor `sergei23090` ha incorporado un adaptador LoRA de rango 1 denominado Russian-Fix v1 directamente en la matriz `output.weight` del primer shard en formato Q8_0.

La finalidad de esta variante es corregir un comportamiento especifico observado en respuestas en ruso del modelo base: la aparicion de palabras sueltas en ingles, mezclas de latino y cirilico dentro de una misma palabra, y caracteres pertenecientes a sistemas de escritura no rusos (CJK, hangul, arabe, persa, hebreo, devanagari, tailandes, etc.). El adaptador no toca el resto de tensores ni el segundo shard, que coincide byte a byte con la fuente de Unsloth.

El modelo tiene relevancia tecnica por dos motivos: por un lado, la ventana de contexto declarada alcanza 1.048.576 tokens con una arquitectura MoE de ratio de activacion muy bajo (7B activos sobre 95B totales), lo que permite despliegues locales de gran contexto en cuantizacion de 4 bits; por otro, el parche de fusion de LoRA en la cabeza de salida es un ejemplo concreto y verificable de correccion de contaminacion linguistica sin reentrenamiento completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE del tipo transformer, identificador GGUF `nemochonk` (denominacion Mistral 5 Nano Preview) |
| Parametros totales | 95.192.439.439 |
| Parametros activos | ~7B activos por token (según la model card: "около 7B активных на токен") |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | Este repositorio: UD-Q4_K_XL (Unsloth Dynamic) sobre el cuerpo y Q8_0 para `output.weight`; formato GGUF v3 en 2 shards |
| Idiomas soportados | `ru`, `en` (la model card del adaptador solo documento pruebas en ruso; los otros 14 idiomas no se verificaron) |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | GGUF v3 (`llama.cpp`), 2 shards por 53.382.844.864 bytes (49,72 GiB) |

Datos adicionales de integridad y origen:

| Campo | Valor |
|---|---|
| Base original | `mistralai/NemoChonk-Nano-95B-A7B-Preview` |
| Origen de la cuantizacion | `unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF`, revision `230bd63684ec5070de38c6feecec8ce2767de429` |
| SHA-256 shard 1 | `750a852b494e1c31c1a30c76af706b28eccc9a3813921195ac494ec8178598f3` |
| SHA-256 shard 2 | `c874ab8b2eac25887ac94889ef1bf966f91945e35f107f020d1f1b84b94ff5c4` |
| SHA-256 shard 1 original | `acaa1922b5c5ec587179a7781ae1d144a985b7929406e9a21c4d59dc0a594c8d` |
| SHA-256 shard 2 original | `c874ab8b2eac25887ac94889ef1bf966f91945e35f107f020d1f1b84b94ff5c4` (identico) |
| Unico tensor modificado | `output.weight` del shard 1, en Q8_0 |
| Metadatos del Hub | 0 descargas, 0 likes; creado el 2026-12-27, actualizado el 2026-12-27 |

## Arquitectura y entrenamiento
El modelo base es una Mixture of Experts con 95.192.439.439 parametros totales y alrededor de 7B activos por token, lo que implica un ratio de activacion cercano a 7,4. La arquitectura se exporta a GGUF con el nombre `nemochonk` y esta disenada para un contexto de hasta 1.048.576 tokens. No se han publicado en la informacion disponible detalles sobre composicion del dataset, numero de tokens de entrenamiento, uso de RLHF, DPO u otros metodos de alineamiento, ni sobre innovaciones como decodificacion especulativa o atencion lineal.

La innovacion principal de esta ficha concreta no esta en el entrenamiento sino en la post-edicion de pesos: un adaptador de rango 1, denominado Russian-Fix v1, se ha fusionado dentro del tensor `output.weight` del primer shard, convertido a Q8_0 en la operacion. El adaptador suprime los siguientes patrones en las respuestas en ruso: palabras inglesas incidentales, caracteres de escrituras ajenas al ruso, fragmentos latinos, cirilico no ruso y palabras con grafias mixtas del tipo `словоword`. Se conservan intactos la cirilica rusa, los digitos, la puntuacion, los tokens especiales, los terminos tecnicos habituales (`API`, `CPU`, `GPU`, `CUDA`, `Python`, `HTML`, `JSON`), las instrucciones LaTeX, los bloques de codigo y las respuestas en ingles. No se necesita un archivo LoRA separado: el adaptador esta incorporado en el archivo GGUF. El adaptador original esta publicado aparte en `sergei23090/NemoChonk-Nano-95B-A7B-Preview-Russian-Fix-LoRA` y existe tambien un checkpoint BF16 con el mismo adaptador en `sergei23090/NemoChonk-Nano-95B-A7B-Preview-russian-fix`.

## Capacidades
- Generacion de texto conversacional en ruso y en ingles, con soporte de turnos multiples y contexto de hasta 1.048.576 tokens.
- Razonamiento extenso: la model card indica que la etiqueta think (modo de pensamiento) estaba activada durante las pruebas, con 72 respuestas con razonamiento registradas.
- Correccion de deriva linguistica en ruso: supresion de palabras inglesas sueltas, escrituras ajenas, cirilico no ruso y fusiones latino-cirilicas en el texto final.
- Preservacion de terminos tecnicos y abreviaturas en latin durante respuestas en ruso.
- Generacion de codigo y de formulas LaTeX sin alteracion por el adaptador.
- Codigo en Python verificable dentro de respuestas en ruso: la prueba manual confirma que el bloque de codigo permanece integro.
- Soporte de plantillas de conversacion via `--jinja` en `llama.cpp`.
- Compatibilidad con servidores tipo OpenAI (`endpoints_compatible`) segun los tags del repositorio.
- Modo multimodal: no incluido en este repositorio; requiere un `mmproj` adecuado del modelo base. Los archivos MTP tampoco se incluyen.
- Tool calling y comportamiento agente: los controles de la herramienta langleak-bench incluyen una categoria `tools` con 12/12 aciertos, lo que evidencia soporte funcional de llamadas a herramientas, aunque no se detalla el esquema exacto.

## Casos de uso
- Atencion al cliente en ruso con conversaciones largas: la ventana de 1.048.576 tokens permite mantener historiales extensos de varias sesiones sin resumen intermedio, y el parche Russian-Fix evita que el modelo introduzca palabras en ingles o caracteres de otras escrituras en un canal de mensajes visto por usuarios finales.
- Asistentes tecnicos de documentacion en ruso: el modelo conserva terminos como `API`, `CUDA`, `llama.cpp` o `vLLM` mientras redacta la explicacion en ruso, lo que lo hace adecuado para manuales, guias de operacion y notas de version.
- Generacion asistida de codigo con comentarios en ruso: los bloques de codigo y las formulas LaTeX se mantienen intactos, y las explicaciones que los acompanan permanecen en ruso limpio; encaja en un pipeline de revision de parches donde el asistente redacta la descripcion del cambio.
- Chatbots multilingues con deteccion de idioma: al soportar `ru` y `en` y responder de forma diferenciada segun el idioma del prompt, es util en portales de soporte con audiencia mixta hispanohablante-rusa o en herramientas internas de empresas con equipos en ambos idiomas.
- Agentes con uso de herramientas: los controles `tools` (12/12) y la compatibilidad con plantillas Jinja permiten insertarlo en un orquestador que envie llamadas a funciones y consuma resultados en un bucle de varios pasos.
- Documentacion legal o tecnica de gran volumen: la ventana de un millon de tokens permite cargar contratos, informes o specs completas para tareas de extraccion y resumen sin fragmentacion agresiva.
- Evaluacion de calidad linguistica: como referencia reproducible (SHA-256 por shard y segundo shard identico al original) para comparar el impacto de fusionar un LoRA de rango 1 en la cabeza de salida frente al modelo base sin parchear.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo aporta evaluaciones del adaptador Russian-Fix, no del rendimiento del modelo en tareas de razonamiento o codigo, y advierte expresamente de que **no se realizo una ejecucion completa de esta compilacion GGUF concreta**: las cifras proceden de otras builds con el mismo adaptador v1.

Verificaciones manuales (sobre IQ3_S, contexto 65536, vision desactivada):

| Prueba | Resultado |
|---|---|
| Relato libre en ruso | 0 palabras latinas y 0 caracteres de escrituras ajenas en el texto final |
| Explicacion en ruso con terminos tecnicos | Terminos `API`, `Python`, `CUDA`, `Transformers`, `llama.cpp`, `vLLM`, `NVIDIA`, `GPU` conservados; 0 escrituras ajenas |
| Instruccion en ingles | Texto en ingles correcto, sin distorsion |
| Respuesta en ruso con ejemplo en Python | Explicacion en ruso y bloque de codigo integro |

langleak-bench 0.6.0 (`--tier full --langs ru`) sobre un paquete MXFP4 con el adaptador v1 incorporado, 36 respuestas en ruso (6 prompts x 6 seeds) y 36 controles, servidor `basalt 0.11.0` en modo `llama`, muestreo `temperature 0.7, top_p 0.8, top_k 20, min_p 0`:

| Metrica | Resultado |
|---|---|
| script-level o broken | 0 / 36 (IC 95%: 0,0-9,7%) |
| + foreign words | 0 / 36 (IC 95%: 0,0-9,7%) |
| thread rule | 0 / 36 (IC 95%: 0,0-9,7%) |
| Controles code / language / names / tools | 6/6, 12/12, 6/6, 12/12 |
| Truncados por limite de tokens | 0 |
| Etiqueta think | activada (72 respuestas con razonamiento) |

Solo se evaluo ruso; los otros 14 idiomas no se verificaron. El adaptador v1 se probo tambien en otra build de Mistral 5 Nano Preview con un protocolo completo de 2304 respuestas: 6 activaciones mecanicas y 3 reales tras revision manual; ejemplos de fugas reales citados: `Пре헤дер`, `rила`, `nовления/ổnовления`.

## Requisitos de hardware
- VRAM estimada para inferencia: el repositorio almacena 49,72 GiB en dos shards; el peso de los tensores UD-Q4_K_XL con la cabeza de salida en Q8_0 ronda ese tamano mas la cache KV. Con contexto largo (hasta 1.048.576 tokens) la cache KV puede dominar el consumo, por lo que el despliegue realista se hace con memoria de GPU de 80 GB o con particionado de capas entre GPU y CPU.
- GPU recomendadas: para residir el modelo completo en una o varias GPU, A100 80 GB, H100 80 GB o dos tarjetas de 48 GB; para cuantizaciones mas agresivas (IQ3_S, mencionado en las pruebas del autor) el requisito baja.
- Consumer GPU: no cabe en RTX 4090 (24 GB) de forma completa; si puede ejecutarse con offload parcial a memoria de sistema usando `llama.cpp`, con el impacto de latencia que implica.
- Opciones de despliegue: `llama.cpp` (libreria declarada), `llama-server` con `--jinja`; tambien soportado por cualquier runtime compatible con GGUF v3. Comando de la model card:
  `llama-server -m NemoChonk-Nano-95B-A7B-Preview-UD-Q4_K_XL-ru-fix-00001-of-00002.gguf --jinja`
  Solo hay que indicar el primer shard: el segundo se carga automaticamente.
- Archivos auxiliares: no se incluyen `mmproj` (para modo vision) ni archivos MTP; deben obtenerse del modelo base si se necesitan.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este repo (`sergei23090/...-Russian-Fix-GGUF`) | 95B totales, ~7B activos | 1.048.576 | Mistral 5 Ecosystem Open-Weight License | GGUF v3, 2 shards, 49,72 GiB | Q4_K_XL + `output.weight` Q8_0 con LoRA rango 1 |
| `unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF` | 95B totales, ~7B activos | 1.048.576 | Mistral 5 Ecosystem Open-Weight License | GGUF v3 | Fuente exacta de la cuantizacion, revision `230bd636...`; sin parche ruso |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 95B totales, ~7B activos | 1.048.576 | Mistral 5 Ecosystem Open-Weight License | Pesos originales | Modelo base sin adaptador |
| `sergei23090/NemoChonk-Nano-95B-A7B-Preview-russian-fix` | 95B totales, ~7B activos | No disponible | Mistral 5 Ecosystem Open-Weight License | Checkpoint BF16 | Mismo adaptador v1, sin cuantizar |
| `sergei23090/NemoChonk-Nano-95B-A7B-Preview-Russian-Fix-LoRA` | Adaptador LoRA | No disponible | No disponible | LoRA separado | Adaptador original; innecesario al usar el GGUF de esta ficha |

No se dispone de resultados de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias
- La **build GGUF concreta de este repositorio no se ha ejecutado de extremo a extremo**: la model card solo confirma una verificacion estructural (dimensiones y tabla de tensores coincidentes con el origen, shard 2 identico byte a byte, unico cambio en `output.weight`). Las metricas de la seccion de benchmarks proceden de builds `.basalt` con el mismo adaptador (IQ3_S y MXFP4), no de este Q4_K_XL.
- El adaptador solo se probo en ruso; los otros 14 idiomas no se evaluaron y pueden presentar regresiones no detectadas.
- Aunque el adaptador elimina la mayoria de fugas, el protocolo de 2304 respuestas registro 3 fugas reales tras revision manual (`Пре헤дер`, `rила`, `nовления/ổnовления`), lo que indica que el filtro no es infalible.
- Riesgo de alucinacion: no hay datos publicados sobre la tasa de alucinacion del modelo base ni del parcheado; aplica el riesgo habitual de los modelos MoE de gran escala.
- Sesgos: no se han publicado evaluaciones de sesgos, toxicidad ni seguridad en la informacion disponible.
- Licencia: Mistral 5 Ecosystem Open-Weight License; el repositorio la declara con `license: other` y `license_name: mistral-5-ecosystem-open-weight-license`. Las condiciones de uso comercial no se detallan en la informacion disponible, por lo que deben revisarse en `LICENSE.md` antes de llevarlo a produccion.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-27, un dia antes de esta ficha: no existe validacion de terceros.
- No incluye `mmproj` ni archivos MTP; el modo vision no esta disponible sin obtenerlos del modelo base.
- El contexto maximo declarado (1.048.576 tokens) no implica que la calidad se mantenga a esa longitud; no hay evaluaciones de degradacion con contexto largo.
- Las pruebas del adaptador usaron configuraciones de muestreo concretas (`temperature 0.7, top_p 0.8, top_k 20, min_p 0` y `temperature 1.0, top_p 1.0, min_p 0.005` en el checkpoint BF16); el comportamiento con otros ajustes no esta documentado.

## Enlaces
- Repositorio GGUF de esta ficha: https://huggingface.co/sergei23090/NemoChonk-Nano-95B-A7B-Preview-UD-Q4_K_XL-Russian-Fix-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantizacion original de Unsloth: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Adaptador LoRA original: https://huggingface.co/sergei23090/NemoChonk-Nano-95B-A7B-Preview-Russian-Fix-LoRA
- Checkpoint BF16 con el adaptador v1: https://huggingface.co/sergei23090/NemoChonk-Nano-95B-A7B-Preview-russian-fix
- Licencia: `LICENSE.md` en el repositorio de esta ficha
- Herramienta de evaluacion langleak-bench 0.6.0: no disponible enlace en la informacion proporcionada
- Paper y blog oficial del modelo base: no disponibles en la informacion proporcionada
