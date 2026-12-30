# saddam213/Krea-2-Raw-NPU2

## Resumen

Krea 2 Raw NPU2 es una conversion del modelo de generacion de imagenes Krea 2 Raw (desarrollado por Krea AI) para ejecutarse sobre las NPU AMD XDNA2 integradas en los procesadores Ryzen AI 300 y posteriores, mediante el paquete .NET `TensorStack.FastFlowLM`. No es un modelo nuevo ni reentrenado: los pesos originales se han reempaquetado en los formatos de bloque que leen los kernels de la NPU, junto con los pesos del codificador de texto y del decodificador que acompanan a la generacion.

La relevancia de esta conversion es de despliegue: permite ejecutar text-to-image en local sobre hardware de consumo con NPU dedicada, sin depender de una GPU discreta ni de la nube. El repositorio ocupa 19,9 GB (9 archivos, 18,5 GB de pesos) y solo funciona dentro de TensorStack.FastFlowLM, no en otros runtimes.

La ficha se centra en los datos disponibles: el autor de la conversion es saddam213, el modelo base es krea/Krea-2-Raw y la licencia efectiva es la Krea 2 Community License heredada del original, con restricciones geograficas explicitas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (generador de imagenes condicionado por texto; pesos repaquetados para kernels AMD XDNA2) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor solo indica reempaquetado en formatos de bloque para NPU; no detalla bits ni esquema) |
| Idiomas soportados | No disponible |
| Licencia | krea-2-community-license (licencia de la comunidad de Krea 2, heredada del modelo original) |
| Formato de pesos | Formatos de bloque nativos de TensorStack.FastFlowLM para NPU (no safetensors ni GGUF estandar; el repo incluye `model.config` y tokenizer) |

Datos adicionales del repositorio: 9 archivos, 18,5 GB de pesos, 19,9 GB de tamanio total de repo. Plataforma objetivo: NPU AMD XDNA2, Ryzen AI 300 series y posteriores. Runtime unico: `TensorStack.FastFlowLM` (.NET), con la carpeta del repo configurada como `FastFlowLMOptions.ModelPath`.

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo original ni su entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo que si se documenta es la naturaleza de esta publicacion: una conversion mecanica de `krea/Krea-2-Raw` en la que los pesos se repaquetaron en los formatos de bloque que leen los kernels de la NPU AMD XDNA2, incluyendo el codificador de texto y el decodificador que operan junto al modelo principal.

La innovacion tecnica destacable no esta en el modelo sino en el objetivo de ejecucion: llevar una pila completa de text-to-image a la NPU integrada de la plataforma Ryzen AI 300, lo que traslada la inferencia a un acelerador de bajo consumo frente a la GPU discreta tradicional. La conversion esta atada a un unico runtime y no es portable a vLLM, llama.cpp, Ollama ni TGI.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image), segun la descripcion del autor.
- Inferencia local sobre NPU AMD XDNA2 (Ryzen AI 300 series y posteriores).
- Integracion en aplicaciones .NET a traves del paquete `TensorStack.FastFlowLM`, apuntando a la carpeta del modelo con `FastFlowLMOptions.ModelPath`.
- Repositorio autocontenido: incluye `model.config`, pesos y tokenizer, de modo que no requiere descargar piezas adicionales del modelo base.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio y modo thinking: no disponible (es un modelo de generacion de imagenes, no un LLM conversacional).

## Casos de uso

- Generacion de imagenes en portatiles con Ryzen AI 300: el modelo se carga en la NPU mediante FastFlowLM y evita depender de una GPU dedicada, lo que permite generar imagenes en equipos ligeros y con menor consumo energetico.
- Prototipado de pipelines .NET de text-to-image: al estar empaquetado como repositorio autocontenido, se puede integrar directamente en una aplicacion .NET estableciendo la ruta del modelo, sin servidores externos ni APIs de terceros.
- Ilustracion y assets en entornos sin conectividad: al ejecutarse en local, encaja en escenarios con requisitos de confidencialidad o sin acceso a la nube donde no se quieren enviar prompts a servicios externos.
- Pruebas comparativas NPU frente a GPU: la version NPU2 permite medir latencia y consumo de la misma familia de modelo sobre XDNA2 frente a otras ejecuciones, util para investigacion sobre eficiencia en hardware de borde.
- Procesos creativos de escritorio: generacion de variaciones de imagen en herramientas de diseno locales donde el usuario controla el hardware y no hay cuotas de generacion por API.
- Verificacion de compatibilidad de kernels: investigadores que trabajan con TensorStack.FastFlowLM pueden usar este repositorio como referencia de un modelo de imagen completo con text encoder y decoder corriendo en NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Plataforma obligatoria: NPU AMD XDNA2 integrada en procesadores Ryzen AI 300 series o posteriores. No se documenta soporte para NPU de generaciones anteriores.
- GPU discreta: no aplica ni es requerida por esta conversion; el runtime es especifico de NPU.
- VRAM: no disponible. La memoria se gestiona en la NPU y no se publica cifra de memoria necesaria.
- Tamanio en disco: 19,9 GB de repositorio (18,5 GB de pesos en 9 archivos).
- Motores de despliegue: unicamente `TensorStack.FastFlowLM` (.NET). No soportado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- No cabe en consumer GPU en el formato publicado: los pesos estan en formatos de bloque especificos de XDNA2 y no son cargables por runtimes convencionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Plataforma objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| saddam213/Krea-2-Raw-NPU2 | No disponible | No disponible | NPU AMD XDNA2 (Ryzen AI 300+) | krea-2-community-license | Hugging Face, 0 descargas, 1 like |
| krea/Krea-2-Raw | No disponible | No disponible | Modelo original (runtime no especificado en esta ficha) | krea-2-community-license | Hugging Face (modelo base) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Restriccion geografica expresa: el autor impide su descarga, acceso o uso a cualquier persona ubicada o residente en el Estado de California (Estados Unidos) o en el Reino Unido, invocando la legislacion AB 853 y SB 1000. Es una clausula que el lector debe evaluar con su asesoramiento legal antes de cualquier uso.
- Uso comercial restringido por la Krea 2 Community License; hay que leer la licencia antes de desplegar en produccion.
- Portabilidad nula: los pesos solo funcionan en `TensorStack.FastFlowLM` sobre NPU XDNA2. No se pueden convertir ni cargar en otros runtimes.
- No es un modelo nuevo: cualquier limitacion o sesgo del original `krea/Krea-2-Raw` (sesgos en la generacion de imagenes, contenido inapropiado, artefactos visuales) se hereda intacto.
- No hay informacion sobre idiomas de prompt soportados, longitud de contexto de texto, ni esquema cuantitativo exacto, lo que dificulta planificar memoria y calidad de salida.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no hay evidencia comunitaria de validacion ni informes independientes de calidad de salida.
- Riesgo de alucinacion visual: como generador de imagenes, puede producir contenido que no corresponde fielmente al prompt; no aplica la nocion de alucinacion textual de un LLM.

## Enlaces

- Repositorio: https://huggingface.co/saddam213/Krea-2-Raw-NPU2
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Licencia (PDF): https://cdn.jsdelivr.net/gh/krea-ai/krea-2@db3984fbc6e13b34c0064990fc2d95ac64d00058/assets/hf_samples/LICENSE.pdf
