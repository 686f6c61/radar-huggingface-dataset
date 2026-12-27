# Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix

## Resumen
Muse-Glimmer-30B-Tenstorrent-Tensix es una cuantizacion de los pesos del modelo multimodal meta-models/Muse-Glimmer-30B, empaquetados en el formato de tiles propio de los NPU Tensix de Tenstorrent (Wormhole y Blackhole). La publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., dentro de su ecosistema de herramientas tensix-runner y tensix-kernels. El objetivo no es entrenar un modelo nuevo, sino hacer viable la inferencia de un modelo de 30B en hardware tensix usando formatos de bloque en coma flotante (bfloat4_b y bfloat8_b) gestionados con GPTQ.

La relevancia practica esta en el entorno de despliegue: es una de las pocas vias documentadas para ejecutar un modelo de 30B con capacidad de imagen-texto en NPUs de Tenstorrent en lugar de GPUs CUDA. El repositorio ocupa 50,1 GB e incluye dos carpetas empaquetadas en formato de tiles: bfp4-packed (23,409 GB) y bfp8-packed (35,991 GB), con divergencia KL media frente a BF16 de 0,03407 y 0,00089 respectivamente.

No se dispone de datos sobre arquitectura interna, composicion del entrenamiento ni idiomas soportados mas alla de los que aparecen en la evaluacion de la cuantizacion (ingles y coreano). El pipeline declarado es image-text-to-text, aunque la model card no detalla la componente de vision.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de meta-models/Muse-Glimmer-30B; el repositorio solo documenta el empaquetado tensix) |
| Parametros totales | 30B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b y bfloat8_b en atencion y MLP; resto en bf16; cuantizacion de bloque con GPTQ (block-floating-point) |
| Idiomas soportados | no disponible (la evaluacion KL cubre texto en ingles y coreano) |
| Licencia | Apache 2.0, con politicas de uso adicionales (USAGE_POLICY.md) |
| Formato de pesos | safetensors empaquetados en tiles (bfp4-packed/, bfp8-packed/); descompresion a grid BF16 safetensors para Transformers >= 5.22.1 |

## Arquitectura y entrenamiento
El repositorio no documenta la arquitectura del modelo base meta-models/Muse-Glimmer-30B: no hay informacion disponible sobre el numero de capas, el tipo de atencion, si emplea mezcla de expertos o si es un transformer denso. Toda la informacion tecnica relevante aqui es posterior al entrenamiento original y se centra en la cuantizacion.

Xylolabs aplica cuantizacion GPTQ con coma flotante de bloque (BFP) sobre las proyecciones de atencion y MLP, aplicando bfloat4_b (4 bits de precision en bloque) o bfloat8_b (8 bits), y manteniendo el resto de los pesos en bf16. Los pesos se empaquetan en carpetas con formato de tiles preparadas para tt-metal, ttnn y tt-forge. Segun la card, la divergencia KL media respecto al modelo BF16 es de 0,03407 para bfp4 y 0,00089 para bfp8, evaluada sobre 15,880 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con y sin plantilla de chat. El empaquetado puede revertirse con `python -m tensix_bfp.packed unpack` para obtener un grid BF16 safetensors ejecutable en Transformers.

## Capacidades
- Generacion de texto en ingles y coreano verificado en la evaluacion KL (otros idiomas no disponibles).
- Procesamiento de entrada imagen-texto segun el pipeline declarado image-text-to-text; la card no detalla tareas de vision concretas.
- Inferencia cuantizada con fidelidad cercana a BF16 en el modo bfp8 (KL 0,00089) y degradacion controlada en bfp4 (KL 0,03407).
- Ejecucion sobre NPUs Tenstorrent Blackhole (chip p300c) y Wormhole en configuraciones multi-chip (hasta 4 chips segun la medicion publicada).
- Descompresion a safetensors BF16 para cargar en Transformers >= 5.22.1 con AutoModelForImageTextToText.
- Soporte de plantilla de chat heredado del modelo base.
- No hay informacion disponible sobre tool calling, function calling, razonamiento multi-paso, agentes, thinking mode ni capacidades de audio.

## Casos de uso
- Despliegue de inferencia on-premise sobre hardware Tenstorrent: el repositorio permite cargar un modelo de 30B en Blackhole o Wormhole sin GPUs CUDA, con la receta de tensix-runner y un conjunto de cuatro chips como referencia publicada.
- Evaluacion comparativa de fidelidad de cuantizacion: investigadores pueden usar las dos carpetas bfp4/bfp8 con su metrica KL para estudiar el equilibrio entre huella de memoria (23,4 GB frente a 36,0 GB) y calidad frente a BF16.
- Servicio de chat multimodal interno con presupuesto energetico ajustado: la medicion a 180 W de TDP en cuatro chips Blackhole p300c (274,2 W de potencia total, 4,985 J/token) hace viable despliegues con restricciones de energia en entornos de laboratorio o borde.
- Prototipado de aplicaciones image-text-to-text ejecutadas en aceleradores no-CUDA: equipos que desarrollan sobre stack tt-metal pueden mantener el modelo en BF16 safetensors via unpack y ejecutar en Transformers para mayor control de depuracion.
- Integracion en pipelines de evaluacion automatizada de modelos de 30B: la exportacion a grid BF16 permite reutilizar el modelo en Transformers y comparar frente a la version empaquetada en tensix en pruebas de regresion de cuantizacion.
- Investigacion sobre cuantizacion de bloque en coma flotante: el proyecto documenta en BENCHMARKS.md la comparacion con alternativas, siendo punto de partida para estudios de bfloat4_b y bfloat8_b en atencion y MLP.
- Despliegue en entornos de espacio de memoria limitado: con bfp4-packed el peso ocupado es de 23,4 GB, lo que encaja en nodos con 32 GB de memoria por dispositivo sin recurrir a precision BF16 completa.

## Benchmarks y rendimiento
Mediciones publicadas en la model card sobre cuatro chips Blackhole p300c (limite de TDP de 180 W, FABRIC_1D_RING), batch 1, decodificacion trazada plana con MTP desactivado, usando tensix-runner del 2026-12-19 y tensix-kernels del 2026-12-17:

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg sostenida (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed/ | 4 | 2.159,54 | 51,01 | 49,92 | 55,00 | 274,2 | 4,985 |

Metadatos de cuantizacion:

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---|---:|---:|
| bfp4-packed/ | Atencion y MLP bfloat4_b; resto bf16 | 23,409 | 0,03407 |
| bfp8-packed/ | Atencion y MLP bfloat8_b; resto bf16 | 35,991 | 0,00089 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. No hay mediciones de bfp8 en el bloque de rendimiento publicado.

## Requisitos de hardware
- Inferencia en NPU Tenstorrent: el repositorio esta empaquetado para chips Tensix Wormhole y Blackhole con tt-metal, ttnn y tt-forge.
- Huella de pesos en disco y memoria: 23,409 GB en bfp4-packed y 35,991 GB en bfp8-packed, siempre en terminos de tamano empaquetado en el repositorio.
- Referencia medida: cuatro chips Blackhole p300c con FABRIC_1D_RING, 180 W de TDP por chip, 274,2 W de potencia total consumida y 4,985 J por token en generacion.
- Rendimiento esperado en esa configuracion: 2.159,54 tok/s de prefill (pp512), 51,01 tok/s en tg128 d0, 49,92 tok/s en tg128 d4096 y 55,00 tok/s de generacion sostenida.
- No hay datos sobre ejecucion en GPU convencionales ni sobre requisitos de VRAM; los datos publicados son solo para NPU Tenstorrent.
- Opciones de despliegue: tensix-runner con tensix-kernels (unico stack documentado); exportacion a Transformers >= 5.22.1 con AutoModelForImageTextToText tras descomprimir a grid BF16 safetensors, sujeto a la memoria y hardware que exija el modelo base.
- No se han publicado estimaciones de latencia con MTP activado ni de otras configuraciones de chips.

## Comparativa con modelos similares
No hay informacion disponible sobre modelos comparables de la misma categoria que hayan sido evaluados en esta ficha. La model card menciona una comparativa con "rivals" en BENCHMARKS.md, pero el contenido no aparece en el material proporcionado. Se puede contrastar unicamente las dos variantes del propio repositorio:

| Variante | Formato | Tamano (GB) | KL media frente a BF16 | Rendimiento publicado |
|---|---|---:|---:|---|
| bfp4-packed | Atencion y MLP bfloat4_b; resto bf16 | 23,409 | 0,03407 | 2.159,54 tok/s pp512; 55,00 tok/s tg sostenida (4x Blackhole p300c) |
| bfp8-packed | Atencion y MLP bfloat8_b; resto bf16 | 35,991 | 0,00089 | no disponible |

Frente al modelo base meta-models/Muse-Glimmer-30B, este repositorio no cambia parametros, licencia ni pipeline (image-text-to-text), sino el formato de pesos y el soporte de ejecucion sobre tensix.

## Limitaciones y advertencias
- La carpeta bfp4 introduce una perdida no trivial de fidelidad: KL media de 0,03407 frente a 0,00089 en bfp8, con riesgo de degradacion en tareas sensibles a la precision numerica.
- No hay datos de evaluacion de calidad en tareas downstream (razonamiento, codigo, vision), por lo que no puede garantizarse el impacto de la cuantizacion mas alla de la metrica KL publicada.
- La evaluacion KL se limita a 15,880 posiciones de ingles y coreano: la cobertura multilingue real es desconocida y no hay informacion sobre otros idiomas.
- El despliegue esta fuertemente atado al stack tensix (tensix-runner, tensix-kernels, versiones concretas del 2026-12-17 y 2026-12-19): no se garantiza compatibilidad con versiones anteriores o posteriores del stack.
- La unica configuracion medida es de cuatro chips Blackhole p300c a 180 W de TDP, con MTP desactivado y batch 1; el rendimiento para otras configuraciones no esta publicado.
- El proyecto es independiente y no cuenta con afiliacion ni respaldo de Tenstorrent Inc.; las marcas Tensix, Wormhole y Blackhole pertenecen a Tenstorrent Inc.
- Licencia Apache 2.0 con politicas de uso en USAGE_POLICY.md: conviene revisar dichas politicas antes de un uso comercial, aunque la licencia base permite uso comercial con las obligaciones habituales (aviso, NOTICE y atribucion).
- El repositorio solo tiene 25 descargas y 0 me gusta en el momento de la consulta: no hay validacion comunitaria amplia que respalde el comportamiento del empaquetado.
- La descompresion a grid BF16 genera pesos en bf16 completos (mayor que las carpetas empaquetadas), por lo que el requisito de memoria al cargar en Transformers crece respecto al tamano empaquetado.
- Riesgo de alucinacion: no disponible; no se han publicado evaluaciones de fidelidad factual del modelo base ni del cuantizado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/muse-glimmer-30b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels (referenciado en la card): https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (referenciado por los recursos graficos): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks internos del repositorio: BENCHMARKS.md (en el propio repositorio de Hugging Face)
- Politica de uso: USAGE_POLICY.md (en el propio repositorio de Hugging Face)
