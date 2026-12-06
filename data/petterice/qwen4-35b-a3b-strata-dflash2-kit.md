# petterice/qwen4-35b-a3b-strata-dflash2-kit

## Resumen

Este repositorio no contiene un modelo de lenguaje en sentido estricto, sino un kit de despliegue y ajuste para ejecutar el modelo Qwen4-35B-A3B con decodificacion especulativa DFlash2 sobre el motor de inferencia Strata, en una configuracion de doble RTX 2080 Ti de 22 GB cada una (44 GB totales) enlazadas por NVLink. Lo publica el usuario petterice bajo licencia MIT y su contenido son dos artefactos binarios: un parche de codigo (`qwen4_dflash2.patch`) contra un commit concreto de Strata y un paquete de pesos cuantizados Q4 del modelo borrador (`qwen4_dflash2_q4.pack`, unos 222,7 MB).

El problema que aborda es la puesta en marcha de un modelo MoE de 35B parametros totales con aproximadamente 3B activos en hardware Turing (`sm_75`), una arquitectura que no dispone de las optimizaciones de las generaciones posteriores (FP8, L2 grande, etc.). El kit incluye una guia en chino de compilacion, empaquetado, variables de entorno seguras y una ruta de ajuste en cuatro fases.

Es relevante por su caracter practico y de nicho: documenta una configuracion de hardware no convencional (2080 Ti con memoria ampliada a 22 GB) y ofrece un modelo borrador cuantizado para acelerar la decodificacion especulativa en ese entorno concreto. No incluye pesos del modelo principal, que deben descargarse por separado desde otro repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (modelo principal Qwen4-35B-A3B); el kit aporta el modelo borrador DFlash2 para decodificacion especulativa |
| Parametros totales | 35B (modelo principal referenciado); modelo borrador: no disponible |
| Parametros activos | Aproximadamente 3B (segun la nomenclatura A3B) |
| Longitud de contexto | no disponible (la guia menciona escenarios de 32K y 64K para KV cache) |
| Tipos de cuantizacion | Q4 (borrador DFlash2); el modelo principal admite Q4_K_S, Q4_K_M, Q6_K y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.pack` (formato propio de Strata); el modelo principal se distribuye en GGUF y se convierte con `strata-control pack` |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. El modelo principal es Qwen4-35B-A3B, un transformer con mezcla de expertos de 35B parametros totales y aproximadamente 3B activos, del que este kit no documenta datos de entrenamiento, composicion del dataset ni fases de RLHF o DPO. El componente propio es DFlash2, un modelo borrador para decodificacion especulativa cuantizado a Q4 y empaquetado en el formato `.pack` de Strata.

La innovacion tecnica del kit reside en la integracion de DFlash2 en Strata mediante un parche contra el commit `209be8e612f987e3f1ccb76f74e2dd16368106eb`, con implementacion en `dflash2.cu`, y en la compilacion especifica para `sm_75` con geometria `q4_lite`. La guia describe variables de entorno para Turing (`STRATA_SM75_PERF`, `STRATA_DF_PLE`, `STRATA_PLE_BATCH`, `STRATA_L2_PERSIST=0`), un parametro `--spec` para el numero de pasos especulativos y una ruta de optimizacion que incluye kernels `mma.sync` FP16/INT8 para los 68 SM del chip.

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa con modelo borrador DFlash2 sobre el motor Strata.
- Soporte de empaquetado y conversion de pesos GGUF a formato `.pack` con `strata-control`.
- Ejecucion multi-GPU con tres topologias descritas: NVLink P2P (`--peer-device`), layer split y doble instancia en paralelo de datos.
- Gestion de KV cache de gran capacidad en memoria de GPU (escenarios de 32K y 64K de contexto).
- Soporte de vision mediante `strata-vision`, con posibilidad de mantener el codificador visual residente en la segunda GPU.
- Ajuste del paso especulativo (`--spec`) entre 8, 10, 12 y 16 para buscar el punto optimo de aceptacion.
- Capacidades del modelo principal (generacion de texto, razonamiento, codigo, tool calling, multilingue): no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue de Qwen4-35B-A3B en estaciones de trabajo con doble RTX 2080 Ti: el kit proporciona la receta completa de compilacion `sm_75` y variables de entorno para arrancar el servidor sin iterar a ciegas.
- Aceleracion de inferencia en hardware Turing: el modelo borrador Q4 permite decodificacion especulativa en GPUs sin las optimizaciones de Ada o Hopper, reduciendo el coste por token generado.
- Servicio de chat de contexto largo: la fase 3 de la guia propone llenar los 44 GB con KV cache residente para eliminar intercambios en conversaciones de 32K o 64K tokens.
- Procesamiento por lotes de alta throughput: la topologia de doble instancia independiente (una por GPU) duplica la capacidad de procesamiento cuando la carga es de tipo batch.
- Inferencia multimodal con vision: combinando `strata-vision` con la memoria libre de la segunda GPU se puede mantener el codificador visual residente y evitar latencias de carga.
- Investigacion sobre decodificacion especulativa: el barrido de `--spec` y la comparacion de topologias de paralelismo sirven para medir longitud media de aceptacion y sobrecarga de verificacion en `sm_75`.
- Recuperacion de hardware de segunda mano: permite reutilizar tarjetas 2080 Ti con memoria ampliada para servir modelos MoE que de otro modo requeririan GPUs mucho mas caras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La guia incluye unicamente una tabla de expectativas basadas en ancho de banda fisico teorico (616 GB/s por 2080 Ti frente a 300 GB/s de una L4), presentada como referencia relativa y no como medicion. Los valores concretos de tokens por segundo no aparecen en el extracto disponible.

## Requisitos de hardware

- Dos RTX 2080 Ti con memoria ampliada a 22 GB cada una (22528 MiB por tarjeta, 44 GB totales) y puente NVLink activo (`NV1` o `NV2` en `nvidia-smi topo -m`).
- Alternativa de una sola tarjeta para la ruta Q4_K_S, que segun la guia ocupa aproximadamente 20 GB por instancia.
- VRAM estimada: alrededor de 20 GB para la configuracion Q4_K en una GPU; hasta 44 GB para Q6_K o Q8_0 repartidos entre ambas tarjetas.
- No cabe en GPUs consumer de 8, 12 o 16 GB; requiere tarjetas de 22 GB o mas, o bien reparto entre varias.
- Despliegue mediante el servidor `strata-server` compilado con `-DCMAKE_CUDA_ARCHITECTURES=75` y `-DSTRATA_MODEL_GEOMETRY=q4_lite`.
- Herramientas auxiliares: `strata-control` (versiones v0.2.28 o 0.1.75.2) y `strata-vision`.
- Latencia y throughput: no disponibles; la guia remite a la tabla de expectativas por ancho de banda y al ajuste de `--spec`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B + DFlash2 (este kit) | 35B totales, ~3B activos | no disponible | MIT | `.pack` (Strata) | Optimizado para `sm_75` y doble 2080 Ti con NVLink |
| Qwen4-35B-A3B (GGUF estandar) | 35B totales, ~3B activos | no disponible | no disponible | GGUF | Sin aceleracion especulativa; requiere llama.cpp u otro motor compatible |
| Qwen4-35B-A3B-UNCENSORED-GGUF (dealignai) | 35B totales, ~3B activos | no disponible | no disponible | GGUF | Variante sin censura citada como fuente de pesos en la guia |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene el modelo principal: solo el parche, el borrador cuantizado y la documentacion. Sin descargar los pesos GGUF por separado el kit no es funcional.
- La guia esta redactada integramente en chino, lo que limita su accesibilidad para parte del publico objetivo.
- Depende de un commit exacto de Strata (`209be8e6...`); cualquier cambio posterior en el motor puede romper la aplicacion del parche.
- El soporte esta limitado a `sm_75` (Turing): las variables de entorno de Ada o Hopper no son trasladables y algunas opciones (`GR_V3`, `QFUSE`, `VHEAD_BITPLANE`) estan explicitamente prohibidas en esta arquitectura.
- Las tarjetas con memoria ampliada a 22 GB son modificaciones no oficiales; la propia guia advierte de la necesidad de pruebas de estabilidad de memoria por riesgo de errores silenciosos sin ECC.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, sin validacion comunitaria de los resultados prometidos.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones idiomaticas del modelo principal; la variante UNCENSORED citada puede ademas carecer de los filtros de seguridad habituales.
- Licencia MIT para el kit, pero la licencia de los pesos del modelo principal debe verificarse en su repositorio de origen antes de un uso comercial.

## Enlaces

- Repositorio del kit: https://huggingface.co/petterice/qwen4-35b-a3b-strata-dflash2-kit
- Motor Strata: https://github.com/Niko1221/Strata
- Pesos GGUF de referencia citados: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF
- Espejo de Hugging Face para redes con acceso lento: https://hf-mirror.com
