# stdlogits/drowse-web-gemma3-4b-instruments

## Resumen

`stdlogits/drowse-web-gemma3-4b-instruments` es un paquete de artefactos de interpretabilidad para el navegador, no un checkpoint de Transformers. Lo publica el proyecto stdlogits como complemento opcional del paquete base `stdlogits/drowse-web-gemma3-4b`, que permite ejecutar Gemma 3 4B en WebGPU desde el navegador. Este repositorio anade las llamadas "lentes" (R lens y S lens), lecturas de unidades internas y un autoencoder disperso (SAE) de Google DeepMind empaquetado para su uso en cliente.

La relevancia es de nicho pero concreta: lleva tecnicas de interpretabilidad mecanicista, habitualmente confinadas a entornos de investigacion con GPU, a un entorno web. El paquete incluye el SAE Gemma Scope 2 de DeepMind para el flujo residual tras la capa 17, con 16k caracteristicas, reempaquetado sin modificaciones. Las lentes se ajustaron sobre FineWeb-Edu (`sample-10BT`, revision `87f09149`).

El repositorio ocupa 4,6 GB y contiene matrices ajustadas y estadisticos, no texto de corpus. La licencia es mixta por componente (`mixed-artifact-licenses`), con el detalle en `LICENSES.md`. No es un modelo entrenado por stdlogits: el modelo subyacente es Gemma 3 4B de Google, y este repositorio solo aporta instrumentos de analisis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Artefactos de interpretabilidad sobre Gemma 3 4B (no es un modelo entrenado) |
| Parametros totales | no disponible (el modelo base es Gemma 3 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | mixta por componente (`mixed-artifact-licenses`, ver `LICENSES.md`) |
| Formato de pesos | safetensors (artefactos para navegador, no checkpoint de Transformers) |

## Arquitectura y entrenamiento

El paquete no entrena un modelo, sino que ajusta instrumentos sobre las activaciones del Gemma 3 4B ya existente. La R lens lee "lo que un vector dispone al modelo a decir"; la S lens lee "que tokens de entrada parece haber leido". Ambas se ajustaron sobre el subconjunto `sample-10BT` de FineWeb-Edu en la revision `87f09149`. El paquete de unidades contiene lecturas y contrastes por capa para neuronas y cabezas de atencion, vinculados a esas lentes y a los estadisticos neutros del paquete base.

El componente de terceros es el SAE Gemma Scope 2 de Google DeepMind para el flujo residual tras la capa 17, variante `resid_post/layer_17_width_16k_l0_medium` con 16k caracteristicas, reempaquetado sin cambios para el navegador. Los manifiestos registran el corpus exacto y su hash; los `ATTRIBUTION.md` acreditan la fuente. No hay datos publicados sobre regimen de entrenamiento del modelo base en esta informacion.

## Capacidades

- Lectura de activaciones del modelo base mediante R lens y S lens.
- Analisis de neuronas y cabezas de atencion con lecturas y contrastes por capa.
- Descomposicion del flujo residual en caracteristicas interpretables mediante el SAE Gemma Scope 2 (16k caracteristicas, capa 17).
- Verificacion de integridad: el catalogo firmado de drowse.ai fija cada descarga a una revision inmutable y comprueba el SHA-256 de cada fichero.
- Ejecucion en navegador via WebGPU, integrado en drowse.ai.
- No soporta generacion de texto por si mismo: es un complemento del paquete base.

## Casos de uso

- Investigacion de interpretabilidad en el navegador: analizar que direcciones de activacion empujan al modelo hacia determinadas continuaciones usando la R lens, sin montar un entorno local con GPU.
- Auditoria de atribucion de entrada: la S lens permite comprobar que tokens de entrada parecen haber sido leidos por el modelo en una respuesta concreta, util para detectar dependencias no evidentes.
- Analisis de caracteristicas con SAE: descomponer el flujo residual tras la capa 17 en 16k caracteristicas de Gemma Scope 2 para estudiar que rasgos se activan ante un prompt dado.
- Docencia y divulgacion: demostraciones interactivas de interpretabilidad mecanicista en un navegador, sin instalacion, con verificacion criptografica de los artefactos.
- Reproducibilidad de estudios: el manifiesto fija corpus y hash, lo que permite replicar analisis sobre exactamente los mismos artefactos.
- Inspeccion de neuronas y cabezas: usar los contrastes por capa para localizar circuitos asociados a un comportamiento concreto antes de disenar experimentos mas costosos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Navegador con soporte WebGPU; el paquete esta disenado para ejecutarse en cliente, no en servidor.
- VRAM estimada: no disponible. El repositorio ocupa 4,6 GB en disco, pero no se especifica el consumo en memoria de los artefactos cargados.
- GPU recomendadas: no disponible. Al ejecutarse via WebGPU, depende de la GPU del equipo del usuario.
- Cabe en GPU de consumo: no disponible con precision; el modelo base es de 4B parametros y el paquete de instrumentos anade matrices y estadisticos.
- Opciones de despliegue: drowse.ai (catalogo firmado) y el repositorio `stdlogits/drowse` en GitHub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un checkpoint de Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stdlogits/drowse-web-gemma3-4b-instruments | Artefactos de interpretabilidad sobre Gemma 3 4B | no disponible (base 4B) | no disponible | mixta por componente | Hugging Face + drowse.ai |
| google/gemma-scope-2-4b-it | SAE de referencia de DeepMind para Gemma 3 4B IT | no aplica (SAE) | no aplica | no disponible en esta informacion | Hugging Face |
| stdlogits/drowse-web-gemma3-4b | Paquete base de drowse para Gemma 3 4B en WebGPU | no disponible (base 4B) | no disponible | no disponible en esta informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto por si mismo, solo instrumentos de analisis sobre el paquete base.
- Las lentes se ajustaron sobre FineWeb-Edu `sample-10BT`; su comportamiento fuera de la distribucion de ese corpus no esta caracterizado en esta informacion.
- La licencia es mixta por componente; es obligatorio revisar `LICENSES.md` antes de cualquier uso, incluido el comercial. El componente Gemma Scope 2 puede arrastrar las condiciones de DeepMind.
- El SAE se reempaqueta "sin cambios"; cualquier limitacion del SAE original de Gemma Scope 2 aplica igualmente aqui.
- Requiere WebGPU y el flujo de instalacion de drowse.ai; no se instala como un checkpoint convencional.
- No hay informacion publicada sobre sesgos, tasas de alucinacion ni cobertura idiomatica de los artefactos.
- Los datos de descargas y likes son cero en el momento de la consulta, lo que indica adopcion muy temprana y escasa validacion externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stdlogits/drowse-web-gemma3-4b-instruments
- Licencias por componente: https://huggingface.co/stdlogits/drowse-web-gemma3-4b-instruments/blob/main/LICENSES.md
- Paquete base: https://huggingface.co/stdlogits/drowse-web-gemma3-4b
- SAE Gemma Scope 2 de DeepMind: https://huggingface.co/google/gemma-scope-2-4b-it/tree/3e94b68be95290aada5b7525cf431d3040f81bb1
- Corpus FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Proyecto drowse en GitHub: https://github.com/stdlogits/drowse
- Edicion web de drowse: https://drowse.ai
- Codigo de drowse.ai: https://github.com/stdlogits/drowse.ai
