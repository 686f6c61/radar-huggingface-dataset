# stdlogits/drowse-web-gemma3-270m

## Resumen

drowse-web-gemma3-270m es un ajuste fino de Gemma 3 270M en su variante instruct (unsloth/gemma-3-270m-it) publicado por stdlogits para alimentar el asistente conversacional de drowse.ai, una aplicacion que ejecuta el modelo integramente en el navegador mediante WebGPU. El modelo se distribuye junto a un "core geometry pack" (estadisticas neutras y variedades de conceptos por contexto) que permite leer y dirigir su generacion en tiempo real, por lo que su proposito principal es servir como modelo interpretable y controlable en local, no como modelo de proposito general.

Con 268.098.176 parametros (268 M) en pesos float16, una ventana de contexto declarada de 2048 y 4096 tokens y un tamano de repositorio de 1,9 GB, es un modelo pequeno orientado a latencia baja y ejecucion en cliente. Su relevancia actual reside en la combinacion de tres factores: inferencia en dispositivo sin servidor (via el motor WebGPU "melatonin"), instrumentacion de interpretabilidad ligada al modelo y una licencia compuesta ("mixed-artifact-licenses") que se evalua por componente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, subtipo gemma3_text en Hugging Face) |
| Parametros totales | 268.098.176 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 2048 y 4096 tokens |
| Tipos de cuantizacion | no disponible (los pesos publicados son float16; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | mixed-artifact-licenses (licencia compuesta por componente; referencia a LICENSES.md) |
| Formato de pesos | safetensors (checkpoint float16 de Transformers; repo de 1,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de unsloth/gemma-3-270m-it, un transformer decoder-only de la familia Gemma 3 con 268 M de parametros, y se ajusta para el caso de uso de drowse.ai. Segun la model card, los pesos se distribuyen en float16 con computo en float32 (`Weights: f16: float16 weights, float32 compute`), lo que reduce el uso de memoria en el dispositivo manteniendo la precision aritmetica en la ejecucion. La conversion desde el checkpoint original se realiza con el script `browser-runtime/convert_f16_artifacts.py` del repositorio `stdlogits/drowse.ai`.

La parte diferencial no es el entrenamiento del modelo en si, que hereda el ajuste instruct del modelo base, sino el "core geometry pack": estadisticas neutras y variedades de conceptos por contexto ajustadas con el motor melatonin mediante el script `webui/scripts/build-hosted-whitener.mjs`. Para el ajuste de estos artefactos y del modelo, la informacion disponible no detalla numero de tokens, composicion del dataset ni si hubo RLHF, DPO u otras etapas posteriores. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en espanol e ingles y otros idiomas, aunque la model card no enumera la lista de idiomas soportados.
- Modo chat: el modelo deriva de una variante instruct y esta pensado para dialogos de multiples turnos breves dentro de 2048 o 4096 tokens de contexto.
- Inferencia en dispositivo en el navegador mediante WebGPU (motor melatonin), sin servidor backend.
- Lectura y direccion de la generacion en tiempo real: las variedades de conceptos del paquete de geometria permiten inspeccionar activaciones y dirigir la salida ("reads and steers it as it generates").
- Compatibilidad con el pipeline `text-generation` de Transformers y con `text-generation-inference` y endpoints compatibles, segun las etiquetas del Hub.
- Instrumentacion adicional disponible en un repositorio separado (lentes R, lentes S, paquetes de unidades y caracteristicas Gemma Scope), no incluida en este repositorio.
- No se documentan soporte de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Asistente conversacional local en el navegador: integrado en drowse.ai, el modelo atiende conversaciones multi-turno en la propia pestana del usuario con contexto de 2048 o 4096 tokens, evitando el envio de datos a un servidor y los costes de inferencia en la nube.
- Investigacion en interpretabilidad de transformers pequenos: el paquete de geometria (estadisticas neutras y variedades de conceptos) permite estudiar activaciones y representaciones intermedias de un modelo de 268 M sin infraestructura de GPU dedicada.
- Control y direccion de la generacion ("steering"): investigadores que quieran sesgar la salida hacia o fuera de un concepto pueden aplicar los manifold del paquete de geometria durante la decodificacion y medir el efecto sobre la respuesta.
- Prototipado de interfaces de IA sin backend: dado que los pesos ocupan 1,9 GB y se cargan desde el catalogo de la app con verificacion SHA-256 por archivo, sirve para demos y pruebas de concepto que deben funcionar sin conexion ni servidores.
- Evaluacion comparativa de modelos reducidos: con 268 M de parametros y tres variantes de artefactos (pesos, geometria e instrumentos), es util como baseline de bajo coste en estudios de calidad de respuesta frente a modelos 8B o superiores.
- Educacion y formacion en IA: al ser un modelo pequeno y con instrumentacion disponible, permite ilustrar el funcionamiento interno de un LLM en talleres, sin requisitos de hardware profesional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye datos de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, y no hay datos de latencia o throughput documentados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,6 GB en float16 solo para pesos (268 M x 2 bytes), mas estado de activaciones y cache KV; el modelo se ejecuta en float16 con computo en float32, por lo que el margen adicional de memoria es relevante.
- GPU recomendadas: no se documentan requisitos concretos; al ejecutarse en WebGPU, la restriccion real es el soporte de WebGPU del navegador y de la GPU del cliente.
- Cabe en GPU de consumo: si, con margen amplio en tarjetas modernas (por ejemplo, RTX 3060 o superiores), y tambien en equipos integrados con WebGPU habilitado.
- Opciones de despliegue: motor WebGPU melatonin (uso previsto), Transformers con `text-generation` (por las etiquetas del Hub) y text-generation-inference con endpoints compatibles.
- Latencia y throughput: no disponibles. El diseno busca latencia baja al ejecutar en dispositivo, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| stdlogits/drowse-web-gemma3-270m | 268.098.176 | 2048 y 4096 tokens | mixed-artifact-licenses | safetensors (float16) | Ajuste para drowse.ai con paquete de geometria e instrumentos de interpretabilidad |
| unsloth/gemma-3-270m-it | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | safetensors | Modelo base del que deriva este checkpoint |
| Gemma 3 (variantes mayores, p. ej. 1B o 4B) | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | safetensors | Misma familia; no comparado en rendimiento por falta de datos |

No se dispone de datos de rendimiento del modelo ni de sus alternativas en la informacion proporcionada, por lo que la comparativa se limita a metadatos estructurales.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan. Al heredar el modelo base, es previsible que arrastre los sesgos del entrenamiento de la familia Gemma 3, pero no se aportan analisis al respecto.
- Riesgo de alucinacion: no se documenta. Con 268 M de parametros, la fiabilidad factologica de este tipo de modelos pequenos suele ser limitada, aunque no hay evaluaciones publicadas que lo cuantifiquen.
- Limitacion de contexto: la ventana declarada es de 2048 o 4096 tokens, muy inferior a la de modelos modernos de proposito general; no es adecuado para documentos largos.
- Idiomas: la informacion disponible no especifica que idiomas soporta con calidad; no se debe asumir cobertura multilingue verificada.
- Licencia: "mixed-artifact-licenses" con evaluacion por componente (LICENSES.md). Antes de un uso comercial o de redistribucion es obligatorio revisar ese archivo, porque las condiciones de los pesos, el tokenizador, el paquete de geometria y los instrumentos pueden diferir y ademas encadenan las del modelo base Gemma.
- Dependencia de WebGPU: el caso de uso principal exige un navegador y una GPU con WebGPU habilitado; en entornos sin esa capacidad el modelo no ejecuta con el motor previsto.
- Instrumentacion separada: los paquetes de lentes R, lentes S, unidades y caracteristicas Gemma Scope viven en otro repositorio, de modo que el control interpretativo completo requiere descargar tambien ese artefacto.
- Verificacion de integridad: la aplicacion fija cada descarga a una revision inmutable del repositorio y comprueba el digest SHA-256 de cada archivo; cualquier descarga manual fuera de ese catalogo pierde esas garantias.

## Enlaces

- Hugging Face: https://huggingface.co/stdlogits/drowse-web-gemma3-270m
- Paquetes de instrumentos (lentes R y S, unidades, caracteristicas Gemma Scope): https://huggingface.co/stdlogits/drowse-web-gemma3-270m-instruments
- Modelo base: https://huggingface.co/unsloth/gemma-3-270m-it
- Revision fijada del modelo base: https://huggingface.co/unsloth/gemma-3-270m-it/tree/23cf460f6bb16954176b3ddcc8d4f250501458a9
- Motor WebGPU melatonin: https://github.com/stdlogits/melatonin
- Repositorio de la aplicacion drowse.ai: https://github.com/stdlogits/drowse.ai
- Aplicacion web: https://drowse.ai
- Licencias por componente: https://huggingface.co/stdlogits/drowse-web-gemma3-270m/blob/main/LICENSES.md
