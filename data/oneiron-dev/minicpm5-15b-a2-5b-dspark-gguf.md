# oneiron-dev/MiniCPM5-15B-A2.5B-DSpark-GGUF

## Resumen

MiniCPM5-15B-A2.5B-DSpark-GGUF es un modelo borrador (drafter) para decodificacion especulativa, desarrollado por el usuario oneiron-dev y pensado para acelerar la inferencia del modelo openbmb/MiniCPM5-15B-A2.5B en llama.cpp. No es un modelo generativo autonomo: se ejecuta junto al modelo objetivo, propone hasta 4 tokens siguientes y el modelo principal los verifica en un unico paso, conservando el prefijo coincidente.

Con 696 millones de parametros en pesos (aproximadamente 0,7B) y distribuido en formato GGUF, el borrador anade unos 1,0 GB de memoria GPU sobre el consumo del modelo objetivo. Segun las mediciones del autor en una RTX 4090 con un solo usuario y 80 prompts de IFEval en decodificacion greedy, el rendimiento pasa de 283,15 tokens/s en solitario a 392,10 tokens/s con el borrador, un factor de 1,38x.

Su relevancia actual radica en que la decodificacion especulativa es una de las tecnicas mas efectivas para reducir la latencia en inferencia local de modelos grandes, y este paquete aporta un borrador ya calibrado y empaquetado para un modelo concreto, con instrucciones de despliegue listas para llama-server y una licencia permisiva Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo borrador para decodificacion especulativa; arquitectura interna no detallada en la informacion) |
| Parametros totales | 696.032.769 (aproximadamente 0,7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (en las pruebas se sirve con -c 4096) |
| Tipos de cuantizacion | GGUF (archivos adapt-130560 y adapt-94208-bare4; cuantizacion exacta no especificada) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | openbmb/MiniCPM5-15B-A2.5B (relacion: drafter) |
| Tamano del repositorio | 4,9 GB |
| Libreria | gguf |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del borrador (tipo de transformer, numero de capas, dimensiones o mecanismo de atencion). Lo que si se especifica es su funcion: se trata de un modelo drafter que predice hasta 4 tokens futuros del modelo objetivo MiniCPM5-15B-A2.5B, que los verifica simultaneamente y acepta el prefijo coincidente. Este esquema corresponde a decodificacion especulativa implementada en llama.cpp mediante el tipo de especulacion `draft-dspark`, con parametros `--spec-draft-n-max 4` y `--spec-draft-p-min 0`.

No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor indica que el borrador fue actualizado el 20 de diciembre de 2026 con nuevos pesos (v1) y que existe una variante reducida, `MiniCPM5-15B-A2.5B-DSpark-adapt-94208-bare4.gguf`, que omite tokens no latinos y esta disenada para ejecutarse solo con `--spec-draft-p-min 0`. Se recomienda usar el archivo principal (`adapt-130560`) para idiomas distintos del ingles.

## Capacidades

- Generacion de tokens candidatos (hasta 4 por paso) para acelerar la decodificacion del modelo objetivo MiniCPM5-15B-A2.5B.
- Integracion con llama.cpp y llama-server mediante el tipo de especulacion `draft-dspark`.
- Soporte de texto en ingles y chino; la variante reducida omite tokens no latinos.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y con el formato conversacional del modelo base.
- No es un modelo autonomo: no realiza generacion independiente, tool calling, razonamiento multi-paso ni tareas de vision por si mismo.
- En las pruebas del autor se ejecuta con el proyector de imagen desactivado (`--no-mmproj`), por lo que no se ha validado con entrada multimodal.

## Casos de uso

- Aceleracion de inferencia local en un solo usuario: el borrador se carga junto a MiniCPM5-15B-A2.5B en llama-server y reduce la latencia de decodificacion de 283,15 a 392,10 tokens/s en una RTX 4090, lo que resulta adecuado para asistentes interactivos en estacion de trabajo.
- Servidores de generacion de codigo en tiempo real: con 476,20 tokens/s medidos en HumanEval, el par modelo-borrador permite completar sugerencias de codigo con baja latencia percibida en editores o herramientas de autocompletado.
- Aplicaciones de matematicas y razonamiento con respuestas largas: los 516,90 tokens/s medidos en GSM8K hacen viable la generacion de cadenas de razonamiento extensas sin penalizacion excesiva de tiempo.
- Despliegue en entornos con GPU de gama alta y un unico inquilino: el sobrecoste de 1,0 GB de VRAM y el requisito de una build de llama.cpp con `--spec-type draft-dspark` lo hacen apto para servidores dedicados con RTX 4090 o superiores.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el repositorio incluye comandos reproducibles y ajustes de benchmark, util para investigadores que comparan borradores en llama.cpp.
- Procesamiento de prompts en ingles y chino: la variante principal conserva tokens no latinos, por lo que sirve para flujos bilingues donde la variante reducida perderia cobertura.
- Integracion en pipelines de generacion de texto por lotes pequenos: aunque el autor advierte de que para multiples usuarios el batch decoding puede ser mas rapido, el borrador aporta ventaja en cargas con concurrencia baja.

## Benchmarks y rendimiento

| Prueba | Modelo objetivo solo | Con DSpark | Contexto de medicion |
|---|---|---|---|
| Benchmark ponderado (IFEval, 80 prompts) | 283,15 tokens/s | 392,10 tokens/s (1,38x) | RTX 4090, un usuario, greedy, texto |
| HumanEval (20 prompts) | no disponible | 476,20 tokens/s | RTX 4090, un usuario |
| GSM8K (20 prompts) | no disponible | 516,90 tokens/s | RTX 4090, un usuario |
| IFEval con sampling a temperatura 1 | no disponible | 1,28x de mejora | RTX 4090 |
| Memoria GPU pico | no disponible | 10.240 MiB | RTX 4090 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval accuracy, GSM8K accuracy) en la informacion disponible. Los datos anteriores miden exclusivamente velocidad de decodificacion. El autor senala que el borrador fue el mas rapido de varios comparados en llama.cpp, pero por un margen pequeno.

## Requisitos de hardware

- VRAM adicional estimada: aproximadamente 1,0 GB sobre el consumo del modelo objetivo MiniCPM5-15B-A2.5B; el pico medido con el par completo es de 10.240 MiB en la configuracion de benchmark.
- GPU recomendada: RTX 4090 (configuracion de las mediciones); no se han publicado datos para A100, H100 u otras GPU.
- Cabe en GPU de consumo: si, segun las mediciones en RTX 4090 con el modelo objetivo en Q4_K_M; no hay datos para tarjetas con menos VRAM.
- Opciones de despliegue: llama.cpp y llama-server, con una build que incluya `--spec-type draft-dspark`; tambien descarga directa con `hf download`.
- Configuracion de referencia: `-ngl 99 -ngld 99 -c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja --spec-type draft-dspark --spec-draft-n-max 4 --spec-draft-p-min 0`.
- Throughput estimado: 392,10 tokens/s ponderados en IFEval con un usuario; 476,20 tokens/s en HumanEval y 516,90 tokens/s en GSM8K con DSpark.
- Latencia: no disponible de forma explicita; se deriva del throughput en las condiciones de prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oneiron-dev/MiniCPM5-15B-A2.5B-DSpark-GGUF | 696M (0,7B) | no disponible | 1,38x sobre MiniCPM5 15B A2.5B en IFEval | Apache 2.0 | Hugging Face, GGUF |
| Otros borradores comparados por el autor en llama.cpp | no disponible | no disponible | ligeramente por debajo en el test principal | no disponible | no disponible |
| MiniCPM5-15B-A2.5B-DSpark-adapt-94208-bare4 (variante reducida) | no disponible | no disponible | similar en ingles, omite tokens no latinos | Apache 2.0 | mismo repositorio |

No se dispone de datos concretos de los borradores alternativos con los que el autor realizo la comparacion, ni de otros drafters publicos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El borrador solo funciona con MiniCPM5-15B-A2.5B; no es compatible con otros modelos.
- La decodificacion especulativa puede alterar el texto generado en empates cercanos entre tokens, incluso con decodificacion greedy; si se requiere exactamente la salida del modelo objetivo, debe omitirse el borrador.
- La mejora de velocidad es menor con sampling a temperatura 1 (1,28x frente a 1,38x en greedy).
- El autor advierte de que la aceleracion es util principalmente con un solo usuario; con multiples usuarios, el batch decoding puede ser mas rapido.
- La variante reducida `adapt-94208-bare4` omite tokens no latinos y solo esta pensada para `--spec-draft-p-min 0`; para otros idiomas debe usarse el archivo principal.
- Las pruebas se realizaron solo con texto y con el proyector de imagen desactivado (`--no-mmproj`); no hay validacion multimodal.
- Requiere una build de llama.cpp que soporte `--spec-type draft-dspark`; versiones sin ese soporte no podran cargarlo.
- Los pesos fueron actualizados el 20 de diciembre de 2026; las descargas anteriores a esa fecha deben renovarse.
- No se han publicado evaluaciones de sesgos, tasas de alucinacion ni calidad de salida especificas del borrador.
- Riesgo de alucinacion: no disponible (el borrador no genera contenido de forma autonoma, pero puede influir en la eleccion de tokens del modelo objetivo).

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/MiniCPM5-15B-A2.5B-DSpark-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- GGUF del modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/MiniCPM5-15B-A2.5B-DSpark-GGUF/resolve/main/oneiron-release.json
