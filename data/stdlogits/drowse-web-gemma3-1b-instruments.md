# stdlogits/drowse-web-gemma3-1b-instruments

## Resumen
`stdlogits/drowse-web-gemma3-1b-instruments` es un paquete de artefactos auxiliares para la aplicacion web de interpretabilidad mecanicista `drowse.ai`, disenados para ejecutarse en navegador sobre WebGPU. No contiene un modelo generativo propio: los artefactos estan pensados para acompanar a la familia de modelos Gemma 3 1B y permitir visualizar o analizar activaciones (lentes R y S, unidades de neuronas y cabezas de atencion, y caracteristicas de SAE).

El paquete incluye matrices ajustadas por el autor sobre activaciones del modelo, contrastes por capa y una version reempaquetada sin cambios del autoencoder disperso Gemma Scope 2 de Google DeepMind (`resid_post/layer_13_width_16k_l0_medium`, 16.000 caracteristicas). Es relevante en el ecosistema de interpretabilidad porque facilita realizar analisis de activaciones en el navegador sin cargar un checkpoint de Transformers.

El autor indica que estos paquetes se han movido al repositorio `stdlogits/drowse-web-gemma3-1b`, bajo `packs/`, y que esta copia se conserva para versiones antiguas de `drowse.ai`.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (paquete de artefactos para modelos Gemma 3 1B; no es un modelo transformer propio) |
| Parametros totales | no disponible (repositorio de 2,0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | `mixed-artifact-licenses` (licencia por componente, ver `LICENSES.md`) |
| Formato de pesos | safetensors y artefactos WebGPU (no es un checkpoint de Transformers) |

## Arquitectura y entrenamiento
El repositorio no distribuye un modelo entrenado, sino un conjunto de artefactos para interpretabilidad: dos lentes del proyecto `drowse` (R, que mide hacia que tiende el modelo a decir un vector; y S, que mide que tokens de entrada parecen haber sido leidos), paquetes de unidades con lecturas y contrastes de neuronas y cabezas de atencion, y la SAE Gemma Scope 2 de Google DeepMind para el flujo residual tras la capa 13. Los artefactos `drowse` fueron ajustados sobre el corpus FineWeb-Edu (`sample-10BT`, revision `87f09149`).

Por componentes, la informacion disponible indica que las lentes y paquetes de unidades contienen matrices y estadisticas ajustadas, no texto del corpus; sus manifiestos registran el corpus exacto y su hash. La SAE se redistribuye sin modificaciones para su uso en navegador.

## Capacidades
- Analisis de interpretabilidad sobre activaciones de Gemma 3 1B mediante WebGPU en navegador.
- Consulta de lentes R y S para estimar disposicion de salida e influencia de tokens de entrada.
- Lectura de neuronas y cabezas de atencion, con contrastes por capa.
- Acceso a 16.000 caracteristicas de Gemma Scope 2 para el residuo posterior a la capa 13.
- Instalacion gestionada por `drowse.ai`, con revision inmutable y verificacion de SHA-256.
- No dispone de generacion de texto, tool calling, agentes, multilingue ni capacidades multimodales propias.

## Casos de uso
- Investigacion de interpretabilidad en el navegador: cargar los paquetes en `drowse.ai` para inspeccionar activaciones de Gemma 3 1B sin desplegar un entorno Python.
- Analisis de neuronas y cabezas de atencion por capa: usar los contrastes incluidos para estudiar como responde el modelo en capas concretas.
- Auditoria educativa de mecanismos internos: emplear las lentes R y S para mostrar que informacion parece estar procesando el modelo a partir de los tokens de entrada.
- Reproducibilidad de estudios de activacion: apoyarse en los manifiestos con corpus y hashes para repetir analisis sobre FineWeb-Edu `sample-10BT`.
- Monitorizacion de propiedades residuales (capa 13): utilizar la SAE de 16k caracteristicas para descomponer activaciones en caracteristicas interpretables.
- Integracion en aplicaciones web de analisis: distribuir los artefactos mediante el catalogo de `drowse.ai`, que fija revisiones y valida integridad SHA-256.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/no disponible: los datos no indican requisitos de memoria porque son artefactos para navegador con WebGPU y no un checkpoint de inferencia.
- GPU recomendadas: no disponible; el uso de WebGPU depende del navegador y del dispositivo del usuario.
- Cabe en GPU de consumidor: no disponible en la informacion.
- Despliegue: carga mediante la aplicacion `drowse.ai` (no se indica vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No disponible. En la informacion proporcionada no hay modelos comparables de la misma categoria (paquetes de interpretabilidad en navegador para Gemma 3 1B). Como referencia, la SAE reempaquetada procede de `google/gemma-scope-2-1b-it`, pero no se ofrecen datos comparativos de rendimiento.

## Limitaciones y advertencias
- No es un modelo generativo utilizable con Transformers; es un conjunto de artefactos para `drowse.ai`.
- La licencia es mixta y depende de cada componente; el uso comercial y la redistribucion deben revisarse en `LICENSES.md`.
- La revision de este repositorio es antigua: los paquetes se han movido a `stdlogits/drowse-web-gemma3-1b`.
- Los datos e infraestructura estan ligados a Gemma 3 1B y a la SAE citada; la validez fuera de esos modelos no esta establecida.
- No hay datos publicados sobre sesgos, alucinacion ni limitaciones de idioma para estos artefactos.
- El uso en produccion requiere verificar revisiones y hashes mediante el catalogo de la aplicacion, ya que un artefacto desactualizado o alterado puede dar resultados no fidedignos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/stdlogits/drowse-web-gemma3-1b-instruments
- Paquetes movidos a: https://huggingface.co/stdlogits/drowse-web-gemma3-1b
- Licencias por componente: https://huggingface.co/stdlogits/drowse-web-gemma3-1b-instruments/blob/main/LICENSES.md
- Aplicacion: https://drowse.ai
- Gemma Scope 2 1B IT: https://huggingface.co/google/gemma-scope-2-1b-it/tree/b0fa29457c3601df0a70c48a15534c738d7c10e0
- Corpus FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Repositorio de drowse.ai: https://github.com/stdlogits/drowse.ai
