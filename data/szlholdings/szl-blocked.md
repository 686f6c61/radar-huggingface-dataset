# SZLHOLDINGS/szl-blocked

## Resumen

SZLHOLDINGS/szl-blocked es un repositorio alojado en Hugging Face por la organizacion SZLHOLDINGS que, segun la propia model card, no contiene un modelo entrenado sino material operativo interno del denominado "estate" de la organizacion. La auditoria realizada el 2026-12-06 confirma que el repositorio alberga 10 archivos y ningun archivo de pesos de modelo, por lo que no existe un artefacto inferible en el sentido habitual del termino. Se trata, por tanto, de un repositorio de herramientas (tooling) y no de un modelo de lenguaje desplegable.

El repositorio esta etiquetado con los tags `szl-estate`, `estate` y `tooling`, y declara licencia Apache 2.0. La libreria asociada es `kernels`, lo que sugiere que el contenido podria estar relacionado con kernels de computo, aunque no se especifica ninguna arquitectura, tamano de parametros ni longitud de contexto. El tamano del repositorio es de 0.0 GB, coherente con la ausencia de pesos.

Su relevancia actual es limitada para la comunidad de desarrolladores e investigadores: al no contener pesos ni documentacion tecnica de un modelo, no es posible evaluarlo como sistema de IA. Esta ficha documenta lo que el repositorio es realmente y advierte de que no debe confundirse con un modelo entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no contiene pesos de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (ningun archivo de pesos en el repositorio) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre arquitectura, datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF, DPO). La model card indica explicitamente que el repositorio es un "estate tooling repository (operational files, not a trainable model)" y que la auditoria recursiva del arbol de archivos no encontro ningun archivo de pesos. Por tanto, no existe un proceso de entrenamiento documentado ni una innovacion tecnica asociada al repositorio.

El contenido declarado corresponde a archivos operativos del estate de SZLHOLDINGS, gobernados por la doctrina interna "measured truth". La libreria `kernels` figura como metadato, pero no se detalla que tipo de kernels ni su funcion.

## Capacidades

- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues.
- No se documentan capacidades especiales (modo thinking, vision, audio).
- El repositorio se describe como material de tooling y linaje interno, sin funcionalidad de inferencia.

## Casos de uso

- Auditoria de linaje de artefactos internos: el repositorio puede servir como registro de procedencia para el estate de SZLHOLDINGS, dado que la model card cita una auditoria con receipt concreto.
- Trazabilidad de repositorios canary: segun la propia card, los repositorios de linaje, tooling, canary e historicos pueden tener cero descargas sin que ello sea un defecto, lo que encaja con un uso de control interno.
- Documentacion de gobernanza: la card referencia la doctrina "measured truth" y un proceso de auditoria, util para equipos que necesiten verificar el estado de activos del estate.
- Verificacion de integridad de repositorios: la auditoria recursiva del arbol de archivos (10 archivos, sin pesos) puede reutilizarse como plantilla de comprobacion en otros repositorios de la organizacion.
- Archivo historico: al no contener pesos, puede actuar como repositorio de referencia para reconstruir el historial de activos del estate.
- No es adecuado para ningun caso de uso de inferencia, generacion de texto, codigo o despliegue en produccion, al no existir modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplicable, no hay pesos de modelo.
- GPU recomendadas: no aplicable.
- Compatibilidad con GPU de consumo: no aplicable.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicable.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No existe un modelo comparable porque el repositorio no contiene un modelo entrenado; comparar con modelos de lenguaje de la misma categoria no seria significativo.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo, por lo que no puede ejecutarse ni evaluarse como sistema de IA.
- Cero descargas y cero likes en el momento de la consulta; la card justifica las cero descargas por tratarse de un artefacto interno, pero ello limita cualquier validacion externa.
- No se especifican idiomas soportados ni arquitectura, lo que impide cualquier evaluacion tecnica.
- La licencia Apache 2.0 se declara en los metadatos, pero al no haber modelo no hay implicaciones practicas de uso comercial sobre pesos.
- La informacion procede exclusivamente de la model card y de los metadatos de Hugging Face; no se ha verificado de forma independiente el contenido de los 10 archivos.
- Riesgo de confusion: el nombre y los tags podrian llevar a interpretar el repositorio como un modelo; la propia card advierte de que es material de tooling.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-blocked
- Receipt de auditoria citado en la card: SZLHOLDINGS/wave-logs, ruta mesh/2026-12-06/ouroboros/lap105-model-audit/ (no se proporciona URL directa)
