# tensorninja2/qwen4-35b-a3b-caveman-1

## Resumen

`qwen4-35b-a3b-caveman-1` es un adaptador LoRA de estilo publicado por el usuario tensorninja2 sobre el modelo base Qwen4-35B-A3B. Su unico proposito declarado es servir como prueba tecnica del soporte de LoRA del motor de inferencia NInfer-4090: transforma el registro de las respuestas del modelo base a un habla telegrafica de cavernicola con acento pirata. No es un modelo entrenado para ninguna tarea real, y el propio autor advierte explicitamente que no debe usarse en produccion.

El adaptador se distribuye en formato propietario `.ninfer` (42.430.464 bytes), no como PEFT, safetensors de Transformers ni GGUF, y requiere el artefacto NInfer del modelo base para cargarse. Tiene rango 16, alpha 32 (plegado en la matriz B) y actua sobre los 13 puntos de adaptacion del transformer de Qwen4, incluyendo atencion, las proyecciones de Gated DeltaNet y el gate y las proyecciones del experto compartido.

Su relevancia es fundamentalmente de infraestructura: demuestra que NInfer puede mantener varios adaptadores en un pool, cargarlos por peticion junto a los pesos base y ejecutar peticiones del modelo base y de adaptadores distintos en el mismo lote de decodificacion, con un coste medido de 1 a 2 ms por ronda de decodificacion en una sola lane. Como ficha de modelo de proposito general, en cambio, sus capacidades son las del base con un cambio de estilo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adapter) sobre transformer Qwen4-35B-A3B con atencion y Gated DeltaNet |
| Parametros totales | no disponible (adaptador de 42.430.464 bytes; el base es un MoE de 35B) |
| Parametros activos | no disponible (el base es A3B, ~3B activos segun su denominacion) |
| Longitud de contexto | no disponible para el adaptador; el base sirve 262.144 tokens en NInfer con KV `rk4v4` y MTP K=2 |
| Tipos de cuantizacion | adaptador en formato `.ninfer`; el base se sirve con expertos en gate/up de 4 bits y down de 5 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` (adaptador generativo; no PEFT, no GGUF, no safetensors estandar) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32, plegado en la matriz B, aplicado sobre los 13 puntos de adaptacion del modelo Qwen4: query, output gate, key, value y output de atencion; `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj` de Gated DeltaNet; y gate, up y down del experto compartido. Quedan sin adaptar los expertos enrutados, el router, el embedding de n-gramas, `lm_head` y el modulo de vision.

El entrenamiento consistio en 120 pasos de 8 filas con rango 16 y alpha 32 sobre el corpus caveman-pirata de 1.093 filas heredado de `qwen3.8-27b-caveman-1`, con el esfuerzo de razonamiento desactivado. El base congelado fueron los pesos del artefacto servido, de modo que el entrenamiento vio los expertos enrutados en sus formatos almacenados de 4 bits (gate/up) y 5 bits (down). La perdida de completado en retencion sobre 107 filas bajo de 3,243 a 1,709. La conversion del directorio PEFT a `.ninfer` se hizo con `tools/convert/qwen4_35b_a3b/convert_lora.py`.

## Capacidades

- Generacion de texto con cambio de registro: respuestas telegraficas en estilo cavernicola-pirata, verificado con temperatura 0 frente al base, que responde con una explicacion Markdown del ciclo de compresion de vapor.
- Carga por peticion: el servidor expone el adaptador como modelo `qwen4-35b-a3b-caveman-1` sobre OpenAI Chat Completions, OpenAI Responses y Anthropic Messages.
- Coexistencia en lote: peticiones al base y a otros adaptadores pueden ejecutarse en el mismo lote de decodificacion.
- Compatibilidad con decodificacion especulativa MTP: la capa MTP genera borradores desde los pesos base y las capas principales adaptadas verifican.
- Capacidades heredadas del base (razonamiento, codigo, matematicas, tool calling, agentes, vision, multilingue): no evaluadas ni garantizadas con el adaptador activo; el autor no establece ninguna precision de tarea.
- No soporta uso como PEFT, Transformers o GGUF: requiere NInfer-4090.

## Casos de uso

- Prueba de integracion de LoRA en NInfer-4090: verificar que un adaptador cargado por peticion altera visiblemente la salida frente al base, usando el ejemplo del refrigerador con temperatura 0 como comprobacion de humo.
- Validacion de pools de adaptadores: comprobar que un pool con dos slots arranca 8 lanes a 262.144 tokens con KV `rk4v4` y MTP K=2, y que rechaza adaptadores convertidos para otro modelo.
- Medicion de sobrecoste en decodificacion: cuantificar el incremento de 1-2 ms por ronda en una lane y de 3-4 ms en una ronda MTP K=2 con ocho lanes, y el consumo de 40,4 MiB de slot de dispositivo por adaptador de rango 16.
- Prueba de batching mixto: enviar en el mismo lote peticiones al base y al adaptador para validar el enrutamiento por nombre de modelo en la API.
- Demostracion de conversion PEFT a `.ninfer`: reproducir el pipeline con `convert_lora.py` y comparar la perdida de retencion (3,243 a 1,709) como referencia de calidad del proceso.
- Experimentacion de estilo controlado en entornos de investigacion: estudiar como un LoRA de rango 16 sobre 13 sitios altera el registro sin tocar router, expertos enrutados ni `lm_head`, siempre fuera de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de calidad es la perdida de completado en retencion sobre 107 filas, que paso de 3,243 a 1,709 durante el entrenamiento. Las cifras de coste son de inferencia: 40,4 MiB por slot de dispositivo, 1-2 ms adicionales por ronda de decodificacion en una lane y 3-4 ms en una ronda MTP K=2 con ocho lanes en RTX 4090 con KV `rk4v4`.

## Requisitos de hardware

- VRAM: no disponible de forma aislada; el adaptador ocupa 40,4 MiB de slot en dispositivo y requiere el artefacto NInfer completo de Qwen4-35B-A3B cargado.
- GPU: el unico hardware documentado es RTX 4090 (arquitectura sm89, build `build-sm89`). No hay datos para A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, en RTX 4090, segun las mediciones del autor con 8 lanes a 262.144 tokens, KV `rk4v4` y MTP K=2.
- Despliegue: exclusivamente mediante `ninfer-serve` de NInfer-4090, con flags `--kv-dtype rk4v4`, `--spec mtp`, `--draft-tokens 2`, `--lora-dir` y `--lora-slots 2`. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: sobrecoste de 1-2 ms por ronda de decodificacion a una lane y 3-4 ms en ronda MTP K=2 a ocho lanes; no se publican valores absolutos de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen4-35b-a3b-caveman-1 | LoRA rango 16 sobre MoE 35B/A3B | no disponible (base 262.144 en NInfer) | `.ninfer` | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | MoE 35B totales, A3B activos | no disponible en la informacion | safetensors y artefacto NInfer | Apache-2.0 | Hugging Face |
| qwen3.8-27b-caveman-1 | LoRA sobre modelo de 27B | no disponible | `.ninfer` | Apache-2.0 | Hugging Face, mismo autor |

La comparativa con alternativas de la misma categoria (adaptadores de estilo para motores de inferencia) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara que es un adaptador de prueba sin uso real previsto y pide explicitamente no emplearlo para trabajo real.
- Solo cambia el registro de la respuesta: no hay precision de tarea establecida para ninguna capacidad.
- La capa MTP no esta adaptada, por lo que la decodificacion especulativa puede aceptar menos tokens borrador que con los pesos base.
- Sin puntos de adaptacion en expertos enrutados, router, embedding de n-gramas, `lm_head` ni vision: estas rutas conservan el comportamiento del base.
- Dependencia total de NInfer-4090 y del artefacto NInfer del base; no es cargable en PEFT, Transformers, llama.cpp ni GGUF.
- El pool rechaza adaptadores convertidos para otro modelo, lo que exige un directorio dedicado solo a adaptadores de Qwen4-35B-A3B.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; el estilo telegrafico puede degradar la precision factual de forma no medida.
- Licencia Apache-2.0, igual que el base, sin restricciones adicionales documentadas para uso comercial, aunque el uso comercial del adaptador carece de sentido por su proposito de prueba.
- Cero descargas y cero likes en el momento de la consulta; sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tensorninja2/qwen4-35b-a3b-caveman-1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Artefacto NInfer del base: https://huggingface.co/tensorninja2/Qwen4-35B-A3B-NInfer
- Adaptador predecesor: https://huggingface.co/tensorninja2/qwen3.8-27b-caveman-1
- Repositorio NInfer-4090: https://github.com/tensorninja/ninfer-4090
