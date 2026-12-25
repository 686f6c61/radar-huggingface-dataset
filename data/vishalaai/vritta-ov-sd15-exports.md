# vishalaai/vritta-ov-sd15-exports

## Resumen

Vritta OV SD1.5 Exports es un repositorio de exportaciones optimizadas con OpenVINO de la flota de modelos de imagen Vritta, derivada de Stable Diffusion 1.5. Lo publica el usuario vishalaai y su proposito declarado es ofrecer pesos afinados para inferencia en CPU e iGPU sin GPU dedicada, aplicando la estrategia de "modelo pequeno" del tier k1. El repositorio no contiene un unico modelo, sino un catalogo de variantes en formato OpenVINO IR junto con las fuentes en formato diffusers.

El paquete incluye nueve directorios de exportacion OpenVINO (aproximadamente 20,6 GB) con variantes int8, Hyper, LCM y TAESD, ademas de las fuentes en diffusers (un pipeline completo de DreamShaper de unos 7,8 GB) y un pipeline de anime con el modelo de difusion anima-turbo-v1.1 y el codificador de texto qwen_3_06b (unos 5,1 GB). El repositorio ocupa 37,1 GB en total.

Su relevancia actual es acotada pero concreta: documenta una via de despliegue de difusion texto-a-imagen en hardware sin GPU con cifras medidas publicadas por el autor (por ejemplo, decodificacion TAESD unas 24 veces mas rapida que el VAE completo). Es un snapshot de investigacion en estado de vista previa, con cero descargas y cero "likes" en el momento de la consulta, y fechado en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (UNet + VAE + codificador de texto) derivada de Stable Diffusion 1.5 |
| Parametros totales | No disponible (la model card no indica recuento de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica a un modelo texto-a-imagen; no se especifica longitud de prompt maxima) |
| Tipos de cuantizacion | OpenVINO IR fp16, int8 con calibracion real, variantes Hyper con operadores fusionados, LCM (few-step) y TAESD para el decodificador |
| Idiomas soportados | No disponible (no se declaran idiomas; los prompts se procesan con el codificador de texto del pipeline base) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | OpenVINO IR (directorios de exportacion), safetensors y formato diffusers para las fuentes |

Detalle de las exportaciones incluidas:

| Export | Tamano | Formato | Notas |
|---|---|---|---|
| dreamshaper | 4,2 GB | OV fp16 | reexportacion base |
| dreamshaper_hyper_ov | 4,1 GB | Hyper fusionado | grafo con operadores fusionados |
| dreamshaper_lcm_ov | 4,2 GB | LCM | muestreo en pocos pasos |
| dreamshaper_hyper_int8_real | 2,5 GB | int8 calibrado real | menor tamano |
| anythingv5_hyper_int8 | 2,8 GB | AnythingV5 int8 | linea anime |
| counterfeit_int8 | 2,8 GB | Counterfeit int8 | linea fotorrealista |
| taesd_decoder | 3 MB | TAESD | autoencoder diminuto |

## Arquitectura y entrenamiento

La arquitectura es la de Stable Diffusion 1.5: un modelo de difusion latente con UNet, VAE y codificador de texto, del que se publican reexportaciones convertidas a OpenVINO IR. Las derivaciones del pipeline base son DreamShaper, AnythingV5 y Counterfeit, mas un pipeline de anime propio (anima-turbo-v1.1) que sustituye el codificador de texto por qwen_3_06b. No se describe en la informacion disponible ningun cambio estructural en la UNet ni en el mecanismo de atencion; el trabajo del repositorio se centra en la conversion, cuantizacion y compilacion de grafos.

No se aportan datos de entrenamiento: ni numero de tokens, ni composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por preferencias. Las innovaciones tecnicas destacables que si aparecen documentadas son de despliegue: fusion de operadores en el grafo Hyper, calibracion real para int8, muestreo LCM para reducir pasos de inferencia y el uso de TAESD como decodificador rapido alternativo al VAE completo. La model card cita mediciones de 1877 ms para la UNet de Counterfeit con un paso, unos 5,6 s por imagen en pipeline completo sobre CPU y una decodificacion TAESD 24 veces mas rapida que el VAE (120 ms frente a 3,6 s).

## Capacidades

- Generacion de imagenes a partir de texto (pipeline text-to-image), con variantes orientadas a estilo anime (AnythingV5, anima-turbo) y a fotorrealismo (Counterfeit).
- Inferencia optimizada para CPU e iGPU mediante OpenVINO IR, sin necesidad de GPU dedicada.
- Cuantizacion int8 con calibracion real para reducir huella de memoria a 2,5-2,8 GB por exportacion.
- Muestreo en pocos pasos con variantes LCM y Hyper.
- Decodificacion acelerada mediante TAESD (3 MB, 120 ms frente a 3,6 s del VAE completo).
- Uso directo con la libreria diffusers (`StableDiffusionPipeline`) o con el pipeline OpenVINO de optimum.intel.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales de entrada.

## Casos de uso

- Generacion de imagenes en equipos sin GPU: portatiles, mini-PC o servidores de CPU pueden ejecutar el pipeline completo en unos 5,6 s por imagen segun las mediciones del autor, con lo que se habilita prototipado y generacion por lotes donde no hay acelerador dedicado.
- Despliegue en iGPU integradas: las exportaciones OpenVINO IR estan pensadas para inferencia en iGPU (la model card habla de CPU/iGPU), util en entornos corporativos con portatiles y estaciones de trabajo sin tarjeta grafica.
- Flujos de trabajo en entornos restringidos sin salida a modelos en la nube: al ser pesos locales con descarga via `hf download`, se pueden instalar en sistemas aislados de red una vez copiado el directorio.
- Generacion de ilustraciones de estilo anime: el directorio `anima-ov/` (anima-turbo-v1.1 + qwen_3_06b) y la exportacion `anythingv5_hyper_int8` sirven para crear ilustraciones y avatares con control de estilo.
- Fotorrealismo con coste reducido: `counterfeit_int8` (2,8 GB) permite generar imagenes fotorrealistas con UNet de un solo paso en 1877 ms, adecuado para pruebas de concepto y prototipos de diseno.
- Prototipado de experiencias de render en el motor Vengiance: el proyecto enlaza el motor de escena/render/fisica `vengiance`, de modo que las exportaciones se pueden integrar como capa de sintesis de imagen en ese ecosistema.
- Investigacion en cuantizacion de modelos de difusion: la disponibilidad simultanea de fp16, int8 calibrado, Hyper y LCM permite comparar en el mismo repositorio el compromiso calidad/velocidad/tamano en el mismo pipeline.
- Preprocesado de lotes en CPU con decodificacion TAESD: para tareas donde la fidelidad del decodificador no es critica, TAESD reduce el tiempo de decodificacion de 3,6 s a 120 ms por imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye mediciones de latencia propias, recogidas en esta tabla:

| Medicion | Valor | Contexto |
|---|---|---|
| UNet 1-step, Counterfeit | 1877 ms | Medicion del autor |
| Pipeline completo | Aproximadamente 5,6 s/imagen | CPU |
| Decodificacion TAESD | 120 ms | Frente a 3,6 s del VAE completo |
| Aceleracion TAESD frente a VAE | 24x | Medido por el autor |

No hay datos de calidad de imagen (FID, CLIP score u otros) en la informacion suministrada.

## Requisitos de hardware

- VRAM/RAM estimada: segun la exportacion elegida, entre 2,5 GB (`dreamshaper_hyper_int8_real`) y 4,2 GB (fp16 o LCM); las variantes int8 de AnythingV5 y Counterfeit ocupan 2,8 GB. El pipeline fuente de DreamShaper en diffusers ocupa unos 7,8 GB y el de anime unos 5,1 GB.
- Objetivo de despliegue declarado: CPU e iGPU, sin GPU dedicada. No se detalla que modelos de CPU ni cuanta RAM del sistema se requiere.
- GPU recomendadas: no disponibles (la model card no propone un objetivo GPU; las rutas son OpenVINO y diffusers/optimum.intel).
- Encaje en GPU de consumo: no se confirma en la documentacion; por tamano de pesos, int8 (2,5-2,8 GB) y fp16 (4,2 GB) serian compatibles en terminos de memoria con tarjetas de consumo de 6-8 GB o mas, aunque el autor no lo valida.
- Opciones de despliegue: OpenVINO IR con optimum.intel, diffusers (`StableDiffusionPipeline`), descarga con `hf download`. Se menciona un ecosistema hermano `vritta-sd-cpp-models` para la ruta GGUF/sd.cpp, pero sin datos de estado.
- Latencia y throughput: unicamente las cifras de la tabla anterior (5,6 s/imagen en CPU, 1877 ms de UNet en un paso). No se documentan throughput en imagenes/segundo ni latencias por variante.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / optimizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vritta OV SD1.5 Exports | No disponible | OpenVINO IR (fp16, int8, LCM, Hyper, TAESD) + diffusers | No disponible | CreativeML OpenRAIL-M | Repositorio publico en Hugging Face, 37,1 GB, 0 descargas |
| Stable Diffusion 1.5 (base) | No disponible en la informacion | Safetensors / diffusers | No disponible | CreativeML OpenRAIL-M | Publico en Hugging Face |
| DreamShaper (derivado de SD 1.5) | No disponible en la informacion | Diffusers, incluve entre las fuentes del repo | No disponible | CreativeML OpenRAIL-M | Publico en Hugging Face |
| AnythingV5 / Counterfeit (derivados anime y fotorrealismo) | No disponible en la informacion | Incluidos como exportaciones int8 | No disponible | CreativeML OpenRAIL-M | Incluidos en este repositorio |

No se dispone de datos comparativos de rendimiento ni de calidad con otros modelos, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Estado de vista previa de investigacion declarado por el autor ("research preview") y descrito como snapshot de archivo; no hay garantia de mantenimiento ni de que los formatos esten estables.
- Repositorio sin traccion: 0 descargas y 0 "likes" en el momento de la consulta. No hay evidencia externa de uso o de validacion de las mediciones.
- Ausencia total de datos de entrenamiento y de evaluacion de calidad (FID, CLIP u otras); las cifras publicadas son solo de latencia.
- Licencia CreativeML OpenRAIL-M: impone restricciones de uso, entre ellas la prohibicion de usos daninos descritos en el anexo de la licencia; debe revisarse antes de uso comercial y de distribucion de derivados.
- Los derivados de SD 1.5 tienden a presentar sesgos en personas y estilos; no se documentan analisis de sesgo en este repositorio.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si en la representacion fiel de atributos del prompt (especialmente en cuantizacion int8 y con pocos pasos LCM).
- La cuantizacion int8 puede degradar calidad de imagen; no se publican comparativas int8 frente a fp16.
- El uso de TAESD acelera la decodificacion (120 ms frente a 3,6 s), pero el autor no documenta la perdida de calidad asociada.
- El codificador de texto de la linea anime (qwen_3_06b) asi como los codificadores de SD 1.5 tienen longitudes de prompt limitadas y no se especifica su ventana maxima.
- No se indican requisitos de sistema (version de OpenVINO, RAM disponible, version de diffusers) mas alla de las instrucciones basicas de carga.
- El repositorio pesa 37,1 GB; descargarlo requiere espacio en disco y tiempo considerables, especialmente con `hf download` del directorio completo.

## Enlaces

- Hugging Face: https://huggingface.co/vishalaai/vritta-ov-sd15-exports
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Sitio del proyecto: https://vritta.com
- Codigo del motor Vengiance: https://github.com/vishalbadmeraa/vengiance
- Repositorios hermanos citados (sin URL): `vritta-sd-cpp-models`, `vritta-vision`, `vritta-image-ecosystem-docs`, `vritta-sd15-tweaks`
- Documentacion interna citada en la model card: `ECOSYSTEM-MAP.md`, `vritta-image-ecosystem-docs/bench_results.json`
