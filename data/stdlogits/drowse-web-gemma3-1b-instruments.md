# stdlogits/drowse-web-gemma3-1b-instruments

## Resumen

`stdlogits/drowse-web-gemma3-1b-instruments` es un repositorio de artefactos para navegador que complementa al modelo base `stdlogits/drowse-web-gemma3-1b`, una adaptación para WebGPU de Gemma 3 1B orientada a interpretabilidad. Lo publica el usuario stdlogits (autor del proyecto drowse) y no contiene pesos de un modelo entrenado, sino paquetes opcionales con lentes de activación, estadísticas de neuronas y cabezas de atención, y características dispersas extraídas de un autoencoder.

El repositorio resuelve un problema concreto: llevar herramientas de interpretabilidad mecanicista (lentes R y S, análisis de unidades y features de Gemma Scope 2) al navegador, de modo que puedan cargarse junto al modelo base en la aplicación drowse.ai sin necesidad de infraestructura de servidor. Es relevante porque el ecosistema de interpretabilidad suele requerir GPU dedicada y frameworks de Python; aquí los artefactos se empaquetan como matrices y estadísticas verificables por SHA-256.

El tamaño del repositorio es de 1,1 GB y la licencia es mixta por componente (`mixed-artifact-licenses`), ya que combina trabajos propios de drowse con un autoencoder de Google DeepMind.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje: paquetes de artefactos de interpretabilidad para Gemma 3 1B (lentes R y S, unidades de neuronas y cabezas de atencion, features de autoencoder disperso) |
| Parametros totales | No disponible (el modelo base asociado es Gemma 3 1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | mixed-artifact-licenses (por componente; ver LICENSES.md) |
| Formato de pesos | safetensors y artefactos empaquetados para navegador (no es un checkpoint de Transformers) |

## Arquitectura y entrenamiento

Los paquetes incluidos son: lentes R y S ajustadas por drowse sobre las activaciones del modelo; el paquete de unidades, con lecturas y contrastes por capa de neuronas y cabezas de atención vinculados a esas lentes y a las estadísticas neutras del paquete principal; y las características de Gemma Scope 2, el autoencoder disperso de Google DeepMind para el flujo residual tras la capa 13 (`resid_post/layer_13_width_16k_l0_medium`, 16 000 características), reempaquetado sin cambios para el navegador.

Las lentes se ajustaron sobre FineWeb-Edu (`sample-10BT`, revisión `87f09149`). Cada paquete incluye un `ATTRIBUTION.md` que acredita el corpus y un manifiesto con el corpus exacto y su hash. Los paquetes contienen matrices y estadísticas ajustadas, no texto del corpus. La lente R indica hacia qué tiende a decir el modelo un vector dado; la lente S indica qué tokens de entrada parece haber leído.

## Capacidades

- Lectura de activaciones del modelo base Gemma 3 1B mediante lentes R y S en el navegador.
- Análisis de neuronas y cabezas de atención por capa, con lecturas y contrastes ligados a las lentes.
- Inspección de 16 000 características del autoencoder disperso de Gemma Scope 2 en el flujo residual de la capa 13.
- Empaquetado optimizado para WebGPU y carga verificada por SHA-256 a través del catálogo de drowse.ai.
- No es un modelo generativo: no produce texto, código ni razonamiento por sí mismo; requiere el paquete base `stdlogits/drowse-web-gemma3-1b`.
- No dispone de soporte de tool calling, agentes ni capacidades multilingües propias.

## Casos de uso

- Depuración de comportamiento en el navegador: inspeccionar qué tokens de entrada parece haber leído el modelo (lente S) durante una generación para detectar atajos o dependencias no deseadas, sin salir de la aplicación web.
- Análisis de direcciones semánticas: usar la lente R para identificar qué vectores del espacio de activaciones predisponen al modelo a emitir determinadas respuestas, útil en estudios de alineamiento y seguridad.
- Monitorización de neuronas y cabezas concretas: con el paquete de unidades, contrastar activaciones entre capas para localizar componentes responsables de un comportamiento específico, por ejemplo un patrón de repetición.
- Exploración de características interpretables: consultar las 16 000 features de Gemma Scope 2 tras la capa 13 para relacionar activaciones del flujo residual con conceptos concretos durante una inferencia en WebGPU.
- Educación y demos interactivas: mostrar en tiempo real cómo cambian las activaciones y las lecturas de lente al modificar un prompt, aprovechando que todo corre en el cliente.
- Reproducibilidad de experimentos: fijar revisiones inmutables y verificar SHA-256 de cada archivo para documentar resultados de interpretabilidad de forma auditable en equipos distribuidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 1,1 GB en disco; es el espacio necesario para alojar los artefactos descargados, adicional al del paquete base.
- La inferencia se ejecuta en el navegador mediante WebGPU, por lo que se requiere un navegador compatible con WebGPU y una GPU con soporte.
- No se especifican GPU recomendadas en la información disponible; al apoyarse en WebGPU, el rendimiento depende del dispositivo del usuario y del modelo base Gemma 3 1B.
- El despliegue se realiza instalando los paquetes a través de drowse.ai; no es un checkpoint para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Notas |
|---|---|---|---|---|
| stdlogits/drowse-web-gemma3-1b-instruments | Artefactos de interpretabilidad para navegador | 1,1 GB | mixed-artifact-licenses | Requiere el paquete base drowse-web-gemma3-1b |
| stdlogits/drowse-web-gemma3-1b | Modelo base para WebGPU | No disponible | No disponible | Paquete principal de drowse para Gemma 3 1B |
| google/gemma-scope-2-1b-it | Autoencoder disperso de Gemma Scope 2 | No disponible | No disponible | Fuente original de las features empaquetadas aquí |

No se dispone de modelos directamente comparables en la misma categoría de artefactos de interpretabilidad para navegador en la información proporcionada.

## Limitaciones y advertencias

- No es un checkpoint de Transformers: no puede cargarse con `AutoModel` ni desplegarse en servidores de inferencia estándar; solo funciona a través de drowse.ai.
- Los artefactos están acoplados al paquete base `drowse-web-gemma3-1b` y a una revisión concreta; actualizar el paquete base puede invalidar las lentes y estadísticas.
- Las lentes se ajustaron sobre FineWeb-Edu (`sample-10BT`), por lo que su comportamiento fuera de ese dominio de texto no está garantizado.
- La licencia es mixta por componente: las features de Gemma Scope 2 provienen de Google DeepMind y pueden tener condiciones distintas a las de los artefactos propios de drowse. Es necesario revisar `LICENSES.md` antes de uso comercial o redistribución.
- No hay información sobre sesgos, límites de contexto ni idiomas, ya que el repositorio no contiene un modelo generativo.
- El proyecto es experimental (0 descargas, 0 likes en el momento de la consulta) y su soporte depende de un único autor.

## Enlaces

- Hugging Face: https://huggingface.co/stdlogits/drowse-web-gemma3-1b-instruments
- Licencias: https://huggingface.co/stdlogits/drowse-web-gemma3-1b-instruments/blob/main/LICENSES.md
- Paquete base: https://huggingface.co/stdlogits/drowse-web-gemma3-1b
- Gemma Scope 2 1B: https://huggingface.co/google/gemma-scope-2-1b-it/tree/b0fa29457c3601df0a70c48a15534c738d7c10e0
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Aplicación drowse.ai: https://drowse.ai
- Repositorio drowse: https://github.com/stdlogits/drowse
- Repositorio drowse.ai: https://github.com/stdlogits/drowse.ai
