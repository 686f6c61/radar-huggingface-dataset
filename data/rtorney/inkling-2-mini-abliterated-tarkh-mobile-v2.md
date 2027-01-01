# RTorney/Inkling-2-Mini-Abliterated-Tarkh-Mobile-v2

## Resumen
Inkling-2-Mini-Abliterated-Tarkh-Mobile-v2 es una cuantizacion con "abliteration" (eliminacion de los mecanismos de rechazo) del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el desarrollador RTorney (Ruben Torney) dentro del ecosistema de inferencia Tarkh. El modelo parte de la arquitectura del base: un transformer con MoE disperso y acoplamiento en bucles (looped transformer) de 24 capas fisicas que se recorren 3 veces para dar 48 capas logicas, con 128 expertos enrutados y top-8 de activacion. La distribucion se ofrece en formato propietario `.tarkh` (variantes TVQ1.5, TVQ2, TVQ2.5 y TVQ4) pensado para ejecucion en CPU en ARM64 (NEON, SDOT, i8mm) y x86-64 con AVX2, orientado a Android, iOS, macOS, Linux y Raspberry Pi 5.

Es relevante porque propone un pipeline concreto de abliteracion para transformers con bucles, un caso donde la tecnica clasica de un unico vector direccional falla: el autor documenta que la direccion de rechazo rota entre iteraciones de bucle (coseno entre L13 y L23 de +0.121, entre L23 y L41 de +0.144) y propone una ortogonalizacion de rango 3 sobre los tensores que escriben en el flujo residual, junto a un sidecar reversible `.steer` de 163 KiB para cambiar el modo sin recompilar pesos.

El punto fuerte es la portabilidad: hay tres niveles de tamano (5,786 GiB, 6,633 GiB y 9,361 GiB en binario) para telefonos de 8-12 GB, Raspberry Pi 5 de 8 y 16 GB y portatiles, sin necesidad de GPU. El punto debil es que todo el andamiaje de evaluacion, cuantizacion y ejecucion es propietario (formato `TARKH001`, runtime Tarkh) y los datos disponibles en la ficha tienen cortes evidentes, por lo que la evaluacion independiente queda pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MoE disperso y recorrido en bucles (24 capas fisicas -> 48 capas logicas mediante bucle 3x[6..18); 128 expertos enrutados, top-8) |
| Parametros totales | no disponible (la ficha no declara el recuento; solo los tamanos de fichero por nivel de cuantizacion) |
| Parametros activos | no disponible (MoE: top-8 de 128 expertos; no se publica el recuento de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TVQ1.5, TVQ2, TVQ2.5, TVQ4 (codebooks y escalas PV-Tuned v2.1); niveles v2-S (TVQ1.5/TVQ2 en expertos, TVQ4 en densas), v2 (TVQ2 expertos, TVQ4 densas), v2-L (TVQ2.5/TVQ4 expertos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tarkh` nativo (cabecera `TARKH001`); sidecar de control `.steer` (`TSTEER01`); modelo base en safetensors BF16+NVFP4 |

## Arquitectura y entrenamiento
El modelo es una cuantizacion del checkpoint oficial `thinkingmachines/Inkling-2-Mini`, que el autor identifica tras inspeccionar las cabeceras binarias como un mixto BF16+NVFP4 de 18,185 GiB (9,492 GiB en NVFP4, 4,983 GiB en FP8, 0,119 GiB en escalas NVFP4, 3,590 GiB de densas, vision, embeddings y atencion en BF16 y 0,001 GiB en F32). La arquitectura base es un MoE disperso con 128 expertos y top-8, organizado en 24 capas fisicas recorridas 3 veces en el tramo [6..18), lo que produce 48 capas logicas. No se especifica en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

La innovacion del fork estan en el metodo de abliteracion. El autor comprueba por SVD que la direccion de rechazo por capa rota entre iteraciones de bucle, de modo que un unico vector de la primera iteracion deja 4 de 20 rechazos en prompts de frontera. La solucion consta de dos vias complementarias. Primera, un sidecar `TSTEER01` de 163 KiB con direcciones biproyectadas en 18 de las 48 capas logicas que cubren los 3 bucles, que hace bajar la probabilidad de rechazo en calibracion del 83,2% al 0,81% con una divergencia KL en prompts benignos de 0,0207 y elimina 0/20 rechazos en el conjunto de retencion. Segunda, un horneado estatico mediante un solver de rango 3 llamado ALM-TVQ, que ortogonaliza los 3.097 tensores que escriben en el flujo residual (`o_proj`, expertos enrutados `down` y `model.llm.embed.weight`) contra el subespacio ortonormal span(L13, L23, L41), que representa el 0,13% de las dimensiones residuales (3 de 2304), con una eliminacion de proyeccion del 94,2% al 97,4% y un coseno medio de reempaquetado de 0,99449 a 0,99729, sin tocar los codebooks ni las escalas de filas de PV-Tuned v2.1.

## Capacidades
- Generacion de texto autoregresiva como tarea principal (`text-generation`), con el razonamiento del bucle 3x caracteristico del transformer en bucles.
- Uso en dispositivos sin GPU: ejecucion en CPU ARM64 (NEON, SDOT, i8mm) y x86-64 (AVX2), con paquetes prepesados por hardware.
- Modo "sin censura" conmutable en caliente mediante sidecar `.steer` y fuerza configurable (`--steer-strength 1.0`), o bien horneado de forma permanente en los pesos `.tarkh`.
- Compatibilidad de inferencia en Android, iOS, macOS, Linux y Raspberry Pi 5 (8 GB y 16 GB).
- Cuantizacion de 1,5 a 4 bits para reducir la huella de memoria a 5,786-9,361 GiB por nivel.
- Capacidades multilingues: no disponible (los idiomas no estan declarados en la ficha).
- Tool calling, funcion calling, agentes, vision o audio: no disponible (la ficha no lo declara, pese a que el checkpoint base incluye pesos de vision segun la inspeccion de ficheros).

## Casos de uso
- Inferencia local en telefono de gama alta (Android o iOS): el nivel v2-S de 5,786 GiB cabe en dispositivos de 8-12 GB de RAM y permite un asistente de texto offline sin GPU ni conexion a la nube.
- Raspberry Pi 5 como servidor domotico o asistente local: los niveles v2-S y v2 de 5,786 y 6,633 GiB estan dimensionados explicitamente para Pi 5 de 8 y 16 GB, lo que lo hace util en automatizacion del hogar o resumenes de correos y notas locales.
- Portatil sin GPU dedicada: el nivel v2-L (9,361 GiB) apunta a portatiles y sobremesas de 16 GB, permitiendo generacion de texto y borradores en entornos de desarrollo sin dependencia de servicios externos.
- Escenarios con contenido sensible o editorial: el modo abliterado evita rechazos en prompts de frontera, lo que encaja en generacion creativa, guiones o analisis de contenido adulto o controvertido donde los modelos alineados bloquean la salida.
- Experimentacion academica sobre abliteracion en arquitecturas con bucles: el metodo documentado (direcciones biproyectadas por bucle y ortogonalizacion de rango 3) y el sidecar reversible son utilidad directa para quien investiga tecnicas de control de comportamiento sin reentrenar.
- Despliegue embebido con huella minima: el rango de 1,5 a 4 bits y la compatibilidad con instrucciones SIMD de ARM64 permiten integrar el modelo en aplicaciones moviles nativas con requisitos estrictos de memoria y arranque.

## Benchmarks y rendimiento
El autor presenta unicamente una auditoria de deriva de cuantizacion en modo teacher-forced (1 paso), comparando contra el mismo nivel de cuantizacion sin abliterar ("stock Tarkh v2.1"). Se miden 457 posiciones sobre un vocabulario de 200.058 tokens.

| Metrica | v2-S con `.steer` activado |
|---|---|
| Derivadas de proyeccion | en tiempo de ejecucion |
| Coseno medio de reempaquetado | identico al stock |
| KL directa media / P95 / P99 | 0,01073 / 0,04941 / 0,09431 |
| KL inversa / JSD | 0,01100 / 0,00267 |
| Acuerdo top-1 / top-5 | 97,37% / 100,00% |
| Volteos de alta confianza (p>=0,90 / p>=0,80) | 0,00% (0/257) / 0,00% (0/293) |
| Delta de perplejidad | +2,05% (3,561 frente a 3,490) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El propio autor advierte que estas metricas teacher-forced no prueban la calidad de generacion en bucle cerrado. La ficha se corta en la tabla de auditoria de la tier v2-S, por lo que faltan las filas de `v2` y `v2-L` y la seccion 4 mencionada (140 rollouts por 3 en bucle cerrado y verificacion en Raspberry Pi 5).

## Requisitos de hardware
- Huella de pesos por nivel (en binario): v2-S 5,786 GiB, v2 6,633 GiB, v2-L 9,361 GiB; sidecar opcional de 163 KiB.
- RAM recomendada en disco y en memoria: el nivel v2-S se marca para telefonos de 8-12 GB y Raspberry Pi 5 de 8 y 16 GB; el nivel v2 para telefonos de 12 GB, Pi 5 de 16 GB y portatiles; el nivel v2-L para telefonos de gama alta de 16 GB, portatiles y sobremesas.
- GPU: no requiere GPU; el runtime esta optimizado para CPU ARM64 (NEON, SDOT, i8mm) y x86-64 (AVX2). No se mencionan GPU dedicadas tipo A100, H100 o RTX 4090.
- Cabe en hardware de consumo: si, en telefonos de 8-12 GB o superiores, Raspberry Pi 5 y portatiles de 16 GB, siempre que se disponga del runtime Tarkh.
- Opciones de despliegue: runtime Tarkh (`RubenTorney/tarkh`) con los paquetes `.tarkh`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Abliterated-Tarkh-Mobile-v2 | no disponible (24 capas fisicas, 128 expertos top-8) | no disponible | Solo deriva de cuantizacion, sin benchmarks estandar | Apache 2.0 | `.tarkh` en Hugging Face, runtime Tarkh |
| Inkling-2-Mini-Tarkh-Mobile-v2 (misma familia, sin abliterar) | identico (cuantizacion de Inkling-2-Mini) | no disponible | Identico al comparado; el abliterado mide deriva contra el | Apache 2.0 | `.tarkh` en Hugging Face |
| `thinkingmachines/Inkling-2-Mini` (modelo base) | no disponible (checkpoint mixto BF16+NVFP4 de 18,185 GiB) | no disponible | No disponible | Apache 2.0 | Hugging Face |
| Modelos MoE dispersos de la misma clase | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible no permite una comparativa cuantitativa frente a alternativas de otra casa que no esten en esta familia.

## Limitaciones y advertencias
- Alucinacion: no se han publicado evaluaciones de fidelidad o de tasa de alucinacion; la unica evaluacion es de deriva de distribucion.
- Abliteracion: eliminar los mecanismos de rechazo quita tambien las salvaguardas frente a peticiones daninas, lo que obliga a anadir filtros o politicas externas antes de exponerlo en produccion.
- Sesgos: no se han publicado analisis de sesgo; al estar ya abliterado, la distribucion de salida a la que es mas vulnerable no esta documentada.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no figuran en la informacion disponible, por lo que el despliegue debe validarlo antes de uso en produccion.
- Formato y dependencia del runtime: el formato `.tarkh` y el sidecar `TSTEER01` son propietarios; sin el runtime Tarkh no se puede ejecutar el modelo, lo que limita su integracion con herramientas habituales como vLLM, llama.cpp o Ollama.
- Metodologia: la auditoria mostrada es teacher-forced a 1 paso y solo para el nivel v2-S con sidecar activado; la seccion de evaluacion en bucle cerrado (140 rollouts por 3) y la verificacion real en Raspberry Pi 5 quedan referenciadas pero no aparecen en la informacion disponible.
- Licencia: Apache 2.0, permisiva para uso comercial, pero la responsabilidad del uso fraudulento o danino del modelo no cuesta en el desarrollador; conviene documentar el origen del fork y su ejecucion.
- Semantica de la tier `v2-S` con `.steer`: la tabla muestra que con el sidecar activado no se modifica el peso (el coseno de reempaquetado es el del stock); los cambios reales son en tiempo de ejecucion y el delta de perplejidad del +2,05% debe tenerse en cuenta.

## Enlaces
- Hugging Face: https://huggingface.co/RTorney/Inkling-2-Mini-Abliterated-Tarkh-Mobile-v2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante sin abliterar: https://huggingface.co/RTorney/Inkling-2-Mini-Tarkh-Mobile-v2
- Repositorio del runtime Tarkh: https://github.com/RubenTorney/tarkh
- Sitio del autor: https://rubentorney.com
- Nota: la busqueda web devolvio un resultado no relacionado (https://www.labanquepostale.fr/particulier/connexion-espace-client.html) que no se corresponde con el modelo y se descarta.
