# OkazeO/qwen4-35b-eval-v4

## Resumen

`OkazeO/qwen4-35b-eval-v4` es un paquete de pesos de evaluacion cifrados, distribuidos en formato propietario `.omnim` (30,49 GiB en total, repartidos en cuatro ficheros: tres fragmentos principales y un fichero auxiliar). Segun la model card, esta pensado para ejecutarse exclusivamente dentro del contenedor de runtime `qwen4-vk-eval:2026-12-v4`, orientado a hardware Intel Core Ultra X7 358H con GPU integrada Arc B390 y backend Vulkan.

El nombre del repositorio sugiere que se trata de una variante de 35.000 millones de parametros de una hipotetica familia "Qwen4", pero la informacion publicada no confirma arquitectura, numero de parametros reales, longitud de contexto ni datos de entrenamiento. La model card solo documenta el empaquetado, la verificacion de integridad mediante `SHA256SUMS` y el procedimiento de descarga.

Su relevancia practica es muy limitada fuera del entorno previsto: los ficheros son payloads binarios cifrados que no pueden cargarse con herramientas GGUF estandar sin la imagen de runtime correspondiente y una licencia `license.lic` autorizada que se distribuye por separado. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 23 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el nombre sugiere 35B, sin confirmar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato propietario `.omnim` cifrado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (requiere `license.lic` autorizada, condiciones no publicadas) |
| Formato de pesos | `.omnim` (cifrado, propietario; no compatible con GGUF estandar) |

Datos adicionales del repositorio: tamano total 4,8 GB en el hub frente a los 30,49 GiB declarados en la model card (posible diferencia por almacenamiento comprimido o por el contenido real subido), etiquetas `evaluation`, `encrypted`, `vulkan`, `region:us`, sin pipeline declarado.

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la documentacion disponible. La model card no describe si se trata de un transformer denso, un modelo MoE, una arquitectura hibrida o cualquier otra variante, ni detalla numero de capas, dimensiones de atencion, mecanismo de atencion o vocabulario.

Tampoco hay datos sobre el proceso de entrenamiento: no se indica el volumen de tokens, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La unica informacion tecnica relevante es operativa: los pesos estan optimizados, segun el autor, para reducir el TTFT en escenarios de baja concurrencia y disminuir el consumo de VRAM en el runtime Vulkan `qwen4-vk-eval:2026-12-v4`. Los runtimes legacy `v1` a `v3` siguen usando el repositorio `OkazeO/qwen4-35b-eval`.

## Capacidades

- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision en la informacion disponible.
- No se indica soporte de tool calling ni function calling.
- No se indica soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues.
- No se mencionan modos especiales como thinking mode, vision o audio.
- Lo unico verificable es el proposito declarado: paquete de pesos para evaluacion dentro de un runtime Vulkan concreto, con cifrado y control de licencia.

## Casos de uso

- Evaluacion interna en hardware Intel Core Ultra X7 358H con Arc B390: el paquete esta disenado para ejecutarse en ese entorno mediante el contenedor `qwen4-vk-eval:2026-12-v4`, con verificacion previa de integridad con `sha256sum -c SHA256SUMS`.
- Reproduccion de resultados de evaluacion: el autor indica que las instrucciones completas de despliegue y reproduccion estan en el `README.md` incluido en la imagen de runtime, accesible con `docker run --rm --entrypoint cat qwen4-vk-eval:2026-12-v4 /README.md`.
- Comparativa de TTFT y huella de VRAM frente a versiones anteriores (`v1`-`v3`): el paquete `v4` declara optimizaciones especificas para baja concurrencia y menor VRAM, lo que permite medir mejoras respecto al repositorio legacy.
- Despliegue en espejo para China continental: la model card documenta el uso de `HF_ENDPOINT=https://hf-mirror.com` para descargar el paquete en redes con acceso restringido a Hugging Face.
- Integracion en pipelines de evaluacion con control de licencia: al requerir `license.lic` autorizada, el paquete encaja en flujos internos donde se necesita trazabilidad de acceso a pesos.
- Auditoria de integridad de artefactos: el fichero `SHA256SUMS` permite verificar los cuatro ficheros `.omnim` antes de cargarlos en el runtime, algo util en entornos de evaluacion regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de ningun otro conjunto de evaluacion, ni tampoco cifras de latencia o throughput medidas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El autor menciona una reduccion del consumo de VRAM respecto a versiones anteriores, pero no publica cifras.
- GPU objetivo declarada: Intel Arc B390 (integrada en Intel Core Ultra X7 358H), con backend Vulkan.
- Compatibilidad con GPU consumer NVIDIA/AMD: no documentada; el runtime `qwen4-vk-eval:2026-12-v4` esta orientado a Vulkan sobre el hardware citado.
- Opciones de despliegue: exclusivamente el contenedor `qwen4-vk-eval:2026-12-v4`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, y la model card advierte que las herramientas GGUF estandar no pueden cargar los ficheros `.omnim`.
- Latencia y throughput: no disponibles. El autor afirma optimizaciones de TTFT en baja concurrencia, sin cifras.
- Almacenamiento: 30,49 GiB para los pesos `.omnim` segun la model card, mas el espacio de la imagen Docker del runtime.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no permite identificar modelos comparables con datos verificables de parametros, contexto, rendimiento o licencia. El unico punto de comparacion documentado es el repositorio legacy `OkazeO/qwen4-35b-eval` (versiones `v1`-`v3`), que segun la model card usa un runtime anterior y no incorpora las optimizaciones de TTFT y VRAM del paquete `v4`.

## Limitaciones y advertencias

- Los pesos estan cifrados en formato propietario `.omnim`; no son cargables con llama.cpp, Ollama, vLLM ni otras herramientas estandar sin el runtime especifico.
- Se requiere una `license.lic` autorizada distribuida por separado; sin ella no es posible ejecutar el modelo, y las condiciones de uso comercial no estan publicadas.
- La licencia del modelo no esta declarada en el repositorio, lo que impide determinar si el uso comercial esta permitido.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto.
- El repositorio tiene 0 descargas y 0 likes, y no cuenta con documentacion tecnica publica fuera de la model card; la verificabilidad externa es baja.
- Existe una discrepancia entre el tamano declarado en la model card (30,49 GiB) y el tamano del repositorio en el hub (4,8 GB) que conviene comprobar antes de desplegar.
- El nombre del repositorio sugiere una familia "Qwen4" de 35B, pero no hay confirmacion oficial de que se trate de un modelo de Alibaba/Qwen ni de sus caracteristicas.
- La fecha de creacion y actualizacion (diciembre de 2026) y el caracter de evaluacion del paquete sugieren que no esta pensado para produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OkazeO/qwen4-35b-eval-v4
- Repositorio legacy (versiones `v1`-`v3`): https://huggingface.co/OkazeO/qwen4-35b-eval
- Espejo para China continental: https://hf-mirror.com/OkazeO/qwen4-35b-eval-v4
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
