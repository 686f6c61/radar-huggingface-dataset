# ProprietaryLegal/1cat-vllm-sm70-fork

## Resumen

`ProprietaryLegal/1cat-vllm-sm70-fork` no es un modelo de lenguaje, sino la publicacion del codigo fuente de un fork del motor de inferencia 1Cat-vLLM (a su vez derivado de vLLM), mantenido por PLI Labs, el brazo de investigacion abierta de Proprietary Legal Intelligence. El repositorio distribuye un arbol de codigo fuente limpio (commit `839b68cf62db1af449822250a09c8c1ebdb3dbfc`) derivado de `00193c049ca91eea0883bf7edd35c184cd6a35fd`, con baseline upstream en `2c8b9baa7c4803d84cb8790e41153d47867c08a9`, bajo licencia Apache-2.0.

El fork esta orientado a ejecutar modelos en GPU Nvidia Volta (SM70, V100) e incorpora correcciones especificas para esa arquitectura, como el despacho SM70 D256 GQA para rangos Q8001-Q8191 con KV inferior a 8192, el relleno de placeholders de borradores de salida estructurada antes de construir las mascaras de gramatica, la preservacion de UUID de GPU y la tolerancia a dispositivos con fallos durante la inspeccion NVML de dispositivos mixtos.

El repositorio esta marcado como superseded: PLI Labs indica que este arbol de septiembre de 2026 se conserva como registro historico y que sus despliegues actuales usan builds empaquetados (Volta 12X AmPLIfy y Volta 8X AmPLIfy para DeepSeek-V4.1-Flash en configuraciones de 12 y 8 V100 SXM2). El tamanio del repositorio es de 0.0 GB y no incluye ruedas nativas ni pesos de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codigo fuente de motor de inferencia (fork de vLLM / 1Cat-vLLM), no un modelo |
| Parametros totales | no disponible (no es un modelo de pesos) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible (depende del modelo servido) |
| Tipos de cuantizacion | no disponible en el repositorio; el codigo soporta rutas NVFP4 y EXL3 segun las builds referenciadas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no aplica; se distribuye `1cat-vllm-sm70-839b68cf.tar.gz` con el arbol fuente |

Datos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| Autor | ProprietaryLegal (PLI Labs) |
| Fecha de creacion | 2026-09-30 |
| Ultima actualizacion | 2026-12-25 |
| Descargas | 0 |
| Likes | 1 |
| Tamanio del repositorio | 0.0 GB |
| Entorno de compilacion | CUDA 12.8.93, Python 3.12, PyTorch 2.10, bootstrap SM70 |
| Commit de publicacion | `839b68cf62db1af449822250a09c8c1ebdb3dbfc` |
| Baseline upstream | `2c8b9baa7c4803d84cb8790e41153d47867c08a9` |

## Arquitectura y entrenamiento

No aplica entrenamiento: el artefacto es codigo fuente de un motor de inferencia. El fork se basa en 1Cat-vLLM, proyecto Apache-2.0 derivado de vLLM y hoy renombrado 1CatRT, cuya rama `release/v1.6` conserva el motor antiguo. El baseline upstream ya incluye soporte sustancial de kernels para V100 y DFlash2; la publicacion no reclama autoria sobre esas mejoras.

Los cambios propios del fork respecto al baseline son cuatro: correccion del despacho SM70 D256 GQA para Q8001-Q8191 con KV inferior a 8192 (se usa la ruta densa en lugar de una especializacion Q8192 con padding invalida); relleno de placeholders completados de borradores de salida estructurada antes de la construccion de mascaras de gramatica en la ruta de motor no diferida; preservacion de selecciones de GPU por UUID y tolerancia a dispositivos con fallos en la inspeccion NVML de dispositivos mixtos; e incorporacion de sondas acotadas GLM NVFP4 (primitivas y agrupadas), comprobaciones de procedencia de tipo de router y pruebas de regresion en CPU.

El repositorio no incluye ruedas nativas porque los artefactos compilados existentes conservaban rutas de compilacion privadas. La compilacion debe hacerse en un checkout dedicado y un entorno virtual mediante `tools/bootstrap_glm53_sm70.sh`, segun `BUILD.md`. El codigo bajo `vllm/` es identico al del commit fuente.

## Capacidades

- Servir modelos de lenguaje sobre GPU Nvidia Volta (SM70, V100), con kernels y politicas de atencion especificas para esa arquitectura.
- Decodificacion especulativa con borradores y salida estructurada mediante mascaras de gramatica.
- Ejecucion en paralelo tensor/pipeline (las builds referenciadas usan configuraciones PP x TP, por ejemplo PP3xTP4 en 12 V100 y PP2xTP4 en 8 V100).
- Soporte de cuantizacion NVFP4 y EXL3 en las builds enlazadas fuera del repositorio.
- Inspeccion de dispositivos mixtos con NVML y seleccion de GPU por UUID.
- Sondas y comprobaciones de procedencia de pesos/cuadruplas para modelos GLM NVFP4.
- Pruebas de contrato en CPU: la publicacion reporta 231 pruebas superadas y 3 opcionales omitidas, ademas de Ruff 0.14.0 sin errores en los archivos Python modificados.
- No incluye capacidades de modelo (generacion, vision, tool calling, etc.): estas dependen del checkpoint que se sirva con este motor.

## Casos de uso

- Servir modelos open-weight en flotas heredadas de V100: el fork corrige rutas de atencion SM70 que fallan en el baseline, lo que permite mantener en produccion equipos Volta sin migrar a Ampere o Hopper.
- Decodificacion especulativa con salidas estructuradas en JSON: el arreglo de placeholders antes de construir la mascara de gramatica evita errores en la ruta no diferida del motor, relevante en pipelines de extraccion de datos.
- Despliegue multi-GPU con paridad tensor/pipeline sobre V100 SXM2: las referencias a configuraciones PP3xTP4 y PP2xTP4 indican el patron de despliegue previsto para modelos grandes como DeepSeek-V4.1-Flash cuantizado.
- Entornos con GPU heterogeneas o parcialmente fallidas: la preservacion de UUID y la tolerancia a dispositivos con fallos en NVML facilitan la seleccion determinista de GPU y la tolerancia a fallos en nodos mixtos.
- Reproducibilidad de auditoria legal-tecnica: al ser un arbol fuente limpio con `release.json` y `SHA256SUMS`, permite verificar la procedencia de una build para entornos regulados.
- Base para I+D en inferencia sobre hardware propio: el entorno de compilacion documentado (CUDA 12.8.93, Python 3.12, PyTorch 2.10) sirve de referencia para portar kernels SM70 a nuevas versiones.
- Validacion de cuantizaciones NVFP4 en GLM: las sondas incluidas permiten comprobar consistencia numerica de primitivas agrupadas antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La publicacion solo reporta verificacion de contratos en CPU (231 pruebas superadas, 3 opcionales omitidas) y Ruff 0.14.0 sin errores. No se reclama validacion numerica nueva en GPU ni evaluacion de calidad de modelo.

## Requisitos de hardware

- GPU objetivo: Nvidia Volta con compute capability 7.0 (V100), segun las etiquetas `sm70` y `volta`.
- Configuraciones de referencia en la documentacion: 12x V100 SXM2 (PP3xTP4, NVFP4) y 8x V100 SXM2 (PP2xTP4, EXL3) para DeepSeek-V4.1-Flash.
- VRAM estimada para inferencia: no disponible; depende por completo del checkpoint servido y de la cuantizacion.
- GPU recomendadas: V100 SXM2/PCIe exclusivamente para este fork; no se documenta soporte en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no disponible; el fork esta enfocado a V100 datacenter.
- Opciones de despliegue: motor propio 1Cat-vLLM/1CatRT compilado desde fuente; no hay ruedas nativas publicadas ni integracion documentada con vLLM upstream, llama.cpp, Ollama o TGI para este arbol.
- Latencia y throughput: no disponibles.
- Entorno de compilacion: CUDA 12.8.93, Python 3.12, PyTorch 2.10, script `tools/bootstrap_glm53_sm70.sh`.

## Comparativa con modelos similares

| Proyecto | Tipo | Licencia | Soporte SM70/V100 | Distribucion | Estado |
|---|---|---|---|---|---|
| 1cat-vllm-sm70-fork (este repo) | Fork de motor de inferencia | Apache-2.0 | Explicito, con correcciones SM70 | Solo fuente (tar.gz), sin ruedas | Superseded por PLI Labs |
| 1CatRT (rama release/v1.6) | Motor de inferencia upstream del fork | Apache-2.0 | Parcialmente, sin los arreglos de este fork | Fuente en GitHub | Activo |
| vLLM | Motor de inferencia | Apache-2.0 | Basico; las mejoras SM70 del baseline aparecen antes del fork | Fuente y ruedas | Activo |
| llama.cpp | Motor de inferencia GGUF | MIT | Soporte CUDA amplio, incluido V100 | Fuente y binarios | Activo |

No se dispone de datos de rendimiento comparativos entre estos proyectos en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo: no incluye pesos ni checkpoints, por lo que no puede evaluarse su calidad como modelo.
- El propio autor lo marca como superseded; no es la ruta recomendada para nuevos despliegues.
- No se publica ninguna validacion numerica o de calidad de modelo en GPU; solo pruebas de contrato en CPU.
- No hay ruedas nativas: la compilacion es obligatoria y depende de una cadena de herramientas concreta (CUDA 12.8.93, Python 3.12, PyTorch 2.10).
- Al distribuirse sin NOTICE (no habia fichero NOTICE en la fuente auditada), hay que conservar `LICENSE` y las cabeceras de copyright upstream al redistribuir.
- Alcance limitado a SM70: no debe asumirse soporte ni rendimiento en arquitecturas mas nuevas.
- No hay informacion sobre sesgos, alucinacion ni comportamiento linguistico porque el repositorio no contiene un modelo.
- El historial Git es un unico commit raiz limpio; no permite trazabilidad completa frente al upstream original.

## Enlaces

- [Hugging Face: ProprietaryLegal/1cat-vllm-sm70-fork](https://huggingface.co/ProprietaryLegal/1cat-vllm-sm70-fork)
- [1CatRT (rama release/v1.6)](https://github.com/1CatAI/1CatRT/tree/release/v1.6)
- [vLLM](https://github.com/vllm-project/vllm)
- [Volta 12X AmPLIfy DeepSeek-V4.1-Flash (12x V100 SXM2)](https://github.com/ProprietaryLegal/Volta-12X-AmPLIfy-DeepSeek-V4.1-Flash-1214-NVFP4-12xV100-SXM2-PP3xTP4)
- [Volta 8X AmPLIfy DeepSeek-V4.1-Flash (8x V100 SXM2)](https://github.com/ProprietaryLegal/Volta-8X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-8xV100-SXM2-PP2xTP4)
- [GitHub de ProprietaryLegal](https://github.com/ProprietaryLegal)
- [Hugging Face de ProprietaryLegal](https://huggingface.co/ProprietaryLegal)
- [PLI Labs](https://proprietarylegal.ai/labs.html)
- [Proprietary Legal Intelligence](https://proprietarylegal.ai)
- [Investigacion de PLI](https://proprietarylegal.ai/research/index.html)
- [Contacto](https://proprietarylegal.ai/contact.html)
