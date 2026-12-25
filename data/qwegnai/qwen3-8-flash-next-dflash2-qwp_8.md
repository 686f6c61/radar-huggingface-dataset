# qwegnai/Qwen3.8-Flash-Next-DFlash2-QWP_8

## Resumen

Qwen3.8-Flash-Next-DFlash2-QWP_8 es un paquete de pesos cuantizados publicado por el usuario qwegnai sobre el modelo base incoai/Qwen3.8-Flash-Next-DFlash2. No es un modelo generativo completo, sino un drafter de decodificacion especulativa de 5 capas con arquitectura de difusion por bloques, empaquetado en formato nativo Qwegn (Tile16 HQ8A8_G64) para su uso con el motor de inferencia Qwegn a partir de la version v0.57.0.

El paquete ocupa 740,26 MiB y contiene 603,1 millones de parametros distribuidos en 81 tensores: 36 proyecciones lineales del drafter cuantizadas al 76,07 % del total y 45 tensores de selector, convolucion y normalizacion mantenidos en BF16 (23,93 %). Su funcion es acelerar la decodificacion del modelo principal Qwen3.8-Flash-Next-QWP-Mixed mediante especulacion, con una ganancia declarada de 2,16x y 5,65 tokens por paso.

Resulta relevante para desarrolladores que despliegan modelos Qwen3.8 en Apple Silicon (Metal) y buscan reducir latencia sin perder fidelidad: el autor declara paridad codiciosa bit-exacta al 100 % frente a la decodificacion sin drafter. El repo es de creacion muy reciente (24 de diciembre de 2026), con 0 descargas y 0 likes, por lo que conviene tratarlo como material experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de difusion por bloques de 5 capas (block-diffusion) con selectores, convoluciones y normalizaciones |
| Parametros totales | 603,1 M (81 tensores) |
| Parametros activos | No disponible (no es un MoE; el 76,07 % de los parametros esta en 36 proyecciones lineales cuantizadas) |
| Longitud de contexto | No disponible (depende del modelo principal Qwen3.8-Flash-Next-QWP-Mixed) |
| Tipos de cuantizacion | Tile16 HQ8A8_G64 para 36 proyecciones lineales; BF16 para 45 tensores de selector, conv y norm |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada de incoai/Qwen3.8-Flash-Next-DFlash2) |
| Formato de pesos | Paquete nativo Qwegn (QWP_8); requiere la libreria qwegn y Qwegn v0.57.0+ |

## Arquitectura y entrenamiento

El paquete corresponde a un drafter de decodificacion especulativa basado en difusion por bloques con 5 capas. El esquema de cuantizacion Tile16 HQ8A8_G64 aplica precision de 8 bits con granularidad de grupo G64 y tiles de 16 a las 36 proyecciones lineales del drafter, que representan el 76,07 % de los 603,1 M de parametros. Los 45 tensores restantes (selectores, convoluciones y normalizaciones) se conservan en BF16, presumiblemente porque son mas sensibles a la cuantizacion y su tamano total es reducido (23,93 %).

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni el uso de RLHF o DPO. Tampoco se detalla si el drafter se entreno de forma independiente o por destilacion desde el modelo principal. La innovacion tecnica declarada es doble: por un lado, el formato de empaquetado nativo de Qwegn orientado a Apple Silicon/Metal; por otro, el emparejamiento con Qwen3.8-Flash-Next-QWP-Mixed para decodificacion especulativa con paridad bit-exacta en modo greedy.

## Capacidades

- Generacion de texto asistida como drafter especulativo: propone bloques de tokens tokens que el modelo principal verifica y acepta o rechaza.
- Decodificacion especulativa: 2,16x de aceleracion declarada y 5,65 tokens aceptados por paso con el modelo principal Qwen3.8-Flash-Next-QWP-Mixed.
- Paridad codiciosa bit-exacta al 100 % frente a la decodificacion sin drafter en modo greedy.
- Aceleracion en Apple Silicon via Metal (tags apple-silicon y metal).
- Cuantizacion Tile16 HQ8A8_G64 orientada a reducir huella de memoria y ancho de banda en GPU integradas.
- Soporte de tool calling y funcion calling: no disponible como capacidad propia del drafter; depende del modelo principal.
- Capacidades de agente y razonamiento multi-paso: no son responsabilidad del drafter.
- Capacidades multilingues: no disponibles en la informacion.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Incremento de throughput en despliegue local en Mac: el drafter se carga junto con Qwen3.8-Flash-Next-QWP-Mixed en Qwegn via `--mtp-backend dflash2 --dflash-draft-pack`, y permite pasar de 114,2 tok/s sostenidos a 193,7 tok/s predictivos en el hardware de referencia del autor (no especificado).
- Aplicaciones interactivas de baja latencia en Apple Silicon: al reducir el coste por token generado en servidores con GPU integrada, encaja en asistentes de chat, autocompletado y generacion incremental donde la latencia percibida es critica.
- Pipelines de generacion por lotes en entornos con memoria limitada: los 740,26 MiB del paquete anaden poca huella frente al modelo principal, lo que lo hace viables en equipos de 16-32 GB de memoria unificada.
- Experimentacion con decodificacion especulativa: sirve como referencia reproducible para comparar metodologias de drafter (difusion por bloques frente a drafters autorregresivos) midiendo tasa de aceptacion y speedup.
- Integracion en servidores Qwegn existentes: cualquier despliegue que ya use Qwen3.8-Flash-Next-QWP-Mixed puede activar el drafter sin cambiar el modelo principal, solo anadiendo el flag de backend MTP.
- Evaluacion de cuantizacion selectiva: el compromiso 76,07 % en 8 bits / 23,93 % en BF16 puede usarse como caso de estudio para medir el impacto de mantener en alta precision los modulos no lineales (conv, selector, norm).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento declarados por el autor son de inferencia:

| Metrica | Valor |
|---|---|
| Tokens/s predichos (predictable decode) | 193,7 tok/s |
| Tokens/s sostenidos (sustained decode) | 114,2 tok/s |
| Tokens aceptados por paso | 5,65 |
| Speedup especulativo | 2,16x |
| Paridad con decodificacion greedy | 100 % bit-exacta |
| Tamano del paquete | 740,26 MiB (776.223.085 bytes) |

Las cifras anteriores estan referidas al hardware de referencia del autor, que no se detalla en la model card, y al modelo principal Qwen3.8-Flash-Next-QWP-Mixed.

## Requisitos de hardware

- VRAM o memoria unificada estimada para el drafter: 740,26 MiB de pack (776.223.085 bytes), mas el overhead de runtime de Qwegn. Hay que sumar la memoria del modelo principal Qwen3.8-Flash-Next-QWP-Mixed.
- Se declara compatible con Apple Silicon y Metal; en la model card no se especifica el chip concreto (M1, M2, M3/M4 Max, etc.) asociado a las 193,7 tok/s.
- Compatible con GPU consumer: si, al menos Apple Silicon con Metal. No hay datos sobre NVIDIA/AMD.
- No cabe en GPU consumer de gama baja si se suman los requisitos del modelo principal; el drafter por si solo es ligero (menos de 1 GiB).
- Despliegue: motor Qwegn v0.57.0 o superior, libreria qwegn, con los flags `--kv-mode q4 --lsa-mode auto --no-stream-ngrams --mtp-backend dflash2 --dflash-draft-pack <ruta>`.
- No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, dado que el formato de pesos es propietario de Qwegn.
- Latencia y throughput: los unicos valores conocidos son los declarados por el autor (193,7 y 114,2 tok/s). No hay mediciones independientes.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo base es un drafter propio de Qwegn; no se conocen alternativas equivalentes de otros autores con los mismos parametros, cuantizacion y contexto. Como referencia interna:

| Modelo | Role | Parametros | Formato | Licencia |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-DFlash2-QWP_8 (este) | Drafter cuantizado | 603,1 M | Paquete Qwegn | Apache-2.0 |
| incoai/Qwen3.8-Flash-Next-DFlash2 | Drafter original | No disponible | No disponible | Apache-2.0 (heredada) |
| Qwen3.8-Flash-Next-QWP-Mixed | Modelo principal | No disponible | Paquete Qwegn | No disponible en esta info |

## Limitaciones y advertencias

- No es un modelo autonomo: no genera texto por si mismo; necesita Qwen3.8-Flash-Next-QWP-Mixed y el motor Qwegn v0.57.0+.
- Dependencia fuerte del runtime: solo funciona con la libreria qwegn y su formato propietario, lo que descarta su uso con vLLM, llama.cpp, Ollama o TGI.
- Hardware restringido: el autor declara soporte para Apple Silicon y Metal; no hay evidencia de funcionamiento en GPU NVIDIA o AMD.
- Informacion muy escasa: la model card no detalla licencia del modelo principal, idiomas, contexto, datos de entrenamiento ni detalles de evaluacion mas alla de velocidad.
- Riesgo de alucinacion: heredado del modelo principal; el drafter no puede corregirlo, aunque con paridad bit-exacta greedy el resultado final no deberia cambiar respecto a la decodificacion sin especulacion.
- Repositorio recien publicado (0 descargas, 0 likes) sin validacion comunitaria independiente.
- La cuantizacion HQ8A8_G64 se aplica solo al drafter; no afecta a la precision del modelo principal, pero si puede alterar tasas de aceptacion en modos no greedy.
- La licencia Apache-2.0 se hereda del modelo base; cualquier uso comercial debe verificar tambien las restricciones del modelo principal y de la libreria qwegn.
- No hay datos sobre sesgos, idiomas ni calidad lingueistica del drafter.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qwegnai/Qwen3.8-Flash-Next-DFlash2-QWP_8
- Modelo base: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Modelo principal para decodificacion especulativa: https://huggingface.co/qwegnai/Qwen3.8-Flash-Next-QWP-Mixed
- Repositorio del motor Qwegn: https://github.com/qwegnai/qwegn
