# netprojects/Loyal-6GB-MLX

## Resumen

Loyal-6GB-MLX es una conversion al ecosistema MLX de Apple Silicon del modelo ternario Loyal 6GB de LoyalAI, un modelo de 27.000 millones de parametros construido sobre Qwen3.8-27B y orientado a asistentes personales: seguimiento de instrucciones, llamada a herramientas y ejecucion de tareas multi-paso con razonamiento. La conversion la firma netprojects (Paris Michalas) y no tiene relacion con LoyalAI, aunque hereda la licencia Apache-2.0 del modelo original.

El punto tecnico clave es que los pesos ternarios del decoder se conservan bit a bit (cada valor -1, 0 y +1, junto con sus escalas) y se reempaquetan en grupos afines de 2 bits de MLX de tamano 128, de modo que el modelo corre en `mlx-lm` estandar sin motor parcheado ni codigo adicional. Solo el embedding de tokens y la cabeza de salida se recuantizan a 4 bits. El repositorio ocupa 8,3 GB en disco y mantiene la ventana de contexto completa de 262K tokens del modelo base, con modo de razonamiento activado por defecto.

Su relevancia practica es que lleva un modelo de 27B con contexto de 262K y capacidad de tool calling a un portatil Apple Silicon con memoria unificada de 6-8 GB efectivos de pesos, con una calidad declarada por el editor igual o superior a la del Qwen3.8-27B en 16 bits en las pruebas de seguimiento de instrucciones y uso de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen3.8-27B, con pesos ternarios (TQ1_0) y rotacion Hadamard por bloques (`prism_hadamard_qwen35`) |
| Parametros totales | 27B (segun el modelo base Loyal 6GB); el recuento de parametros del repo figura como sin verificar |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262K tokens (heredada del modelo base) |
| Tipos de cuantizacion | Decoder ternario empaquetado en grupos afines de 2 bits de MLX (tamano de grupo 128); embedding y cabeza de salida en 4 bits (grupo 64); variante alternativa a 1,75 bits por peso en `Loyal-6GB-MLX-1.75bit` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), libreria `mlx` / `mlx-lm` |

## Arquitectura y entrenamiento

La arquitectura es un decoder transformer derivado de Qwen3.8-27B cuyos pesos de decoder son ternarios: cada valor pertenece al conjunto {-1, 0, +1} con una escala asociada por bloque, un esquema de cuantizacion extrema que reduce el modelo a unos 6 GB. La conversion a MLX reempaqueta esos pesos TQ1_0 en grupos afines de 2 bits con tamano de grupo 128 (valor t+1, escala d, sesgo -d), de forma que los valores numericos resultantes son identicos bit a bit a los del fichero del editor. La rotacion Hadamard por bloques que aplica el editor se ejecuta sobre las activaciones en tiempo de carga mediante el tipo de modelo `prism_hadamard_qwen35` de `mlx-lm`, y los signos por columna del editor se pliegan dentro de los valores ternarios. El embedding de tokens y la cabeza de salida se recuantizan a 4 bits con grupo 64 en base estandar.

La conversion parte de la revision `0508997` de `LoyalAI/loyal-6gb`, con el tokenizador de `Qwen/Qwen3.8-27B`, y las comprobaciones de carga y de prompt se validaron en un MacBook Pro M5 Max el 17 de diciembre de 2026. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo etapas de RLHF o DPO. Tampoco se detalla si el modelo base incorpora innovaciones adicionales como decodificacion especulativa o atencion lineal; lo unico documentado en esta ficha es el esquema de cuantizacion ternaria con rotacion Hadamard.

## Capacidades

- Generacion de texto conversacional con plantilla de chat propia del modelo.
- Razonamiento en modo thinking activado por defecto, desactivable mediante `chat_template_kwargs` con `enable_thinking: false`.
- Seguimiento de instrucciones, incluido el cumplimiento de reglas nuevas segun IFBench.
- Llamada a herramientas y function calling, con soporte declarado en BFCL v3 y BFCL v4.
- Ejecucion de tareas multi-paso y uso de memoria de herramientas, segun las pruebas tau2-bench y tau3-bench.
- Contexto largo de hasta 262K tokens, adecuado para conversaciones multi-turno y documentos extensos.
- Capacidades multilingues: no disponible (no se declaran idiomas en la ficha).
- Vision, audio y otras modalidades: no disponibles.

## Casos de uso

- Asistente personal en Mac: el modelo se ejecuta en local con `mlx-lm` y un contexto de 262K tokens, de modo que puede mantener el hilo de una conversacion larga con historial de tareas y preferencias del usuario sin salir del equipo.
- Atencion al cliente automatizada: con tool calling (BFCL v3 y v4) y la plantilla de chat propia, puede consultar sistemas de ticketing o CRM y encadenar varias llamadas dentro de una misma conversacion multi-turno.
- Agentes de automatizacion de tareas: las puntuaciones en tau2-bench (82,4) y tau3-bench (84,2) lo hacen adecuado para flujos donde el modelo debe completar un objetivo llamando a herramientas en secuencia y recordando el estado intermedio.
- Generacion y edicion de codigo asistida: el modelo sigue instrucciones con precision (IFEval 91,8) y puede integrarse en un servidor compatible con OpenAI (`mlx_lm.server`) para autocompletado y refactorizacion en editores locales.
- Analisis de documentos extensos en local: la ventana de 262K tokens permite resumir contratos, informes o expedientes completos sin troceado agresivo, algo relevante en entornos con requisitos de privacidad.
- Prototipado de agentes en portatil: al ocupar 8,3 GB en disco y correr en `mlx-lm` estandar, sirve para desarrollar y depurar bucles de agente y prompts de herramientas antes de desplegar en infraestructura mayor.
- Evaluacion de cuantizacion ternaria: util para investigadores que quieran comparar la variante de 2 bits con la de 1,75 bits (`Loyal-6GB-MLX-1.75bit`), que segun el autor produce las mismas respuestas token a token con 6,8 GB en disco.

## Benchmarks y rendimiento

Cifras publicadas por el editor del modelo base (LoyalAI), comparadas con Bonsai 2.5 27B y Qwen3.8-27B en 16 bits:

| Capacidad | Benchmark | Qwen 3.8 27B | Bonsai 2.5 27B | Loyal 6GB |
|---|---|---:|---:|---:|
| Seguimiento de instrucciones | IFEval | 91,3 | 90,8 | 91,8 |
| Seguimiento de instrucciones (reglas nuevas) | IFBench | 71,0 | 71,0 | 75,9 |
| Resolucion de problemas del usuario | tau2-bench | 80,6 | 82,0 | 82,4 |
| Llamada a herramientas | BFCL v3 | 71,2 | 72,6 | 76,2 |
| Herramientas y memoria | BFCL v4 | 70,8 | 67,2 | 75,0 |
| Finalizacion de tareas | tau3-bench | 72,8 | 73,9 | 84,2 |

No se han publicado resultados de benchmarks especificos de esta conversion MLX en la informacion disponible; las cifras anteriores corresponden al modelo original y el autor de la conversion afirma que los pesos ternarios se conservan bit a bit.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 8,3 GB de pesos en disco para esta build; la variante de 1,75 bits ocupa 6,8 GB.
- Hardware objetivo: Apple Silicon con memoria unificada; la validacion de carga y prompt se hizo en un MacBook Pro M5 Max.
- GPU CUDA (A100, H100, RTX 4090): no aplica, el formato es MLX y la libreria es `mlx-lm`.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 16 GB de memoria unificada de forma holgada; con 8 GB el margen es muy justo al sumar KV cache de 262K tokens.
- Opciones de despliegue: `mlx-lm>=0.32.2` mediante `mlx_lm.generate` o `mlx_lm.server` (servidor compatible con OpenAI); la variante de 1,75 bits requiere `--trust-remote-code` en `mlx-lm` o el paquete `mlx-ternary-pack`.
- Latencia y throughput: no disponibles. El autor indica que el modo `small` de `mlx-ternary-pack` decodifica al 92% de la velocidad de esta build y el modo `fast` a la misma velocidad.
- Parametros de muestreo sugeridos por el editor: temperatura 1.0, top-p 0.95, top-k 20, min-p 0; penalizacion de presencia 1.5 en conversaciones con llamadas a herramientas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Loyal-6GB-MLX (esta ficha) | 27B ternario | 262K | Apache-2.0 | MLX safetensors, `mlx-lm` estandar | Conversion de LoyalAI/loyal-6gb; 8,3 GB en disco |
| Loyal-6GB-MLX-1.75bit | 27B ternario | 262K | Apache-2.0 | MLX safetensors, `mlx-lm` con `--trust-remote-code` o `mlx-ternary-pack` | 6,8 GB en disco, mismas respuestas token a token segun el autor |
| Bonsai 2.5 27B | 27B | no disponible | no disponible | no disponible | Referencia de benchmarks del editor; IFEval 90,8, BFCL v3 72,6 |
| Qwen 3.8 27B (16 bits) | 27B | 262K (heredado) | no disponible | no disponible | Referencia de benchmarks del editor; IFEval 91,3, BFCL v3 71,2 |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta analisis de sesgo en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; el modo thinking activado por defecto puede aumentar la latencia y el consumo de tokens, y conviene desactivarlo cuando no se necesite.
- Limitaciones de contexto e idioma: la ventana de 262K tokens exige KV cache proporcional, lo que reduce el margen de memoria en equipos con poca RAM unificada; no se declaran idiomas soportados, por lo que el rendimiento fuera de ingles y chino (idiomas tipicos de la familia Qwen) no esta verificado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base es de LoyalAI y esta conversion no esta afiliada a LoyalAI; conviene revisar `LICENSE` y `NOTICE` del repositorio.
- Caveats de produccion: la build depende de `mlx-lm>=0.32.2` y del tipo de modelo `prism_hadamard_qwen35`; no es portable a CUDA sin reconversion. El recuento de parametros del repo figura como sin verificar. En conversaciones con herramientas, la penalizacion de presencia de 1.5 puede alterar nombres, IDs o codigo que deban repetirse literalmente; el autor recomienda bajarla hacia 0 en ese caso.
- Los benchmarks son cifras del editor del modelo base, no verificadas de forma independiente para esta conversion MLX.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Loyal-6GB-MLX
- Modelo base: https://huggingface.co/LoyalAI/loyal-6gb
- Variante de 1,75 bits: https://huggingface.co/netprojects/Loyal-6GB-MLX-1.75bit
- Tokenizador de referencia: https://huggingface.co/Qwen/Qwen3.8-27B
- Paquete de empaquetado ternario: https://github.com/internet-projects/mlx-ternary-pack
- Sitio del autor de la conversion: https://netprojects.com
