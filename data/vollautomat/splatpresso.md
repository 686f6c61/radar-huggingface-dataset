# vollautomat/splatpresso

## Resumen

Splatpresso es un repositorio de Hugging Face publicado por `vollautomat` que no contiene un modelo entrenado por su autor, sino copias convertidas de dos redes de terceros orientadas a reconstruccion 3D: VGGT-µ (estimacion de poses de camara y estructura de la escena) y XFeat (extraccion de caracteristicas locales para matching). Los pesos estan pensados para una demo de investigacion no comercial que reconstruye escenas 3D en el navegador mediante WebGPU, con tecnicas de structure-from-motion.

El repositorio ocupa 0,2 GB y almacena los pesos en un formato binario propio (matrices grandes en `f16` y el resto en `f32`, con cabecera JSON), dividido en 8 fragmentos para VGGT-µ y un fichero para XFeat. No se dispone de informacion sobre arquitectura interna detallada, numero de parametros, contexto ni idiomas en la model card.

Su relevancia es acotada pero concreta: permite ejecutar un pipeline de fotogrametria/3D en cliente (navegador) sin servidor, aunque con restricciones legales importantes derivadas de la procedencia de los pesos (VGGT-µ se entreno con salidas de VGGT-Ω, bajo licencia FAIR Noncommercial Research License, y su encoder se basa en DINOv3).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal de vision; VGGT-µ con encoder basado en DINOv3 y XFeat para caracteristicas locales) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (no aplica: vision/3D) |
| Tipos de cuantizacion | no disponible (formato propio con matrices en `f16` y resto en `f32`) |
| Idiomas soportados | no disponibles |
| Licencia | dinov3-license / uso no comercial (restricciones adicionales de VGGT-Ω) |
| Formato de pesos | formato binario propio (cabecera JSON u32 + datos `f16`/`f32` little endian, alineados a 16 bytes); `vggtmu-0.bin` a `vggtmu-7.bin` y `xfeat.bin` |

## Arquitectura y entrenamiento

El autor indica explicitamente que no ha entrenado estas redes: son conversiones de dos modelos ajenos. VGGT-µ v1.0, de Ludvig Dillén, David Nordström y otros, se corresponde con una red de estimacion de estructura y poses de camara (structure-from-motion implicitamente resuelto), cuyo encoder se basa en DINOv3. XFeat, de Guilherme Potje y otros, es un extractor de caracteristicas locales acelerado.

Las transformaciones aplicadas en la conversion son de caracter tecnico y no de entrenamiento: almacenamiento de matrices grandes en 16 bits y el resto en 32 bits; en VGGT-µ, reordenado de filas de las matrices de atencion para el embedding rotatorio, fusion de algunas capas y eliminacion de pesos no necesarios; en XFeat, plegado de la normalizacion por lotes dentro de las convoluciones y reorganizacion de pesos como matrices 4x4. No hay informacion en la ficha sobre numero de tokens, dataset de entrenamiento ni uso de RLHF/DPO.

## Capacidades

- Estimacion de poses de camara y estructura 3D a partir de imagenes (VGGT-µ).
- Extraccion y matching de caracteristicas locales entre imagenes (XFeat).
- Pipeline de structure-from-motion para reconstruccion de escenas.
- Ejecucion en navegador mediante WebGPU en la demo del autor.
- Capacidades de generacion de texto, codigo, matematicas, tool calling y agentes: no disponibles (no es un modelo de lenguaje).

## Casos de uso

- Reconstruccion 3D en navegador: la demo utiliza WebGPU para ejecutar VGGT-µ y XFeat en cliente y evitar infraestructura de servidor; adecuado para prototipos de investigacion.
- Fotogrametria de objetos pequenos con pocas imagenes: el objetivo de VGGT-µ permite obtener poses de camara sin calibracion previa, util en experimentos academicos.
- I+D en pipelines de SfM sin necesidad de GPU en servidor: al correr en WebGPU, facilita demos reprodutibles desde un portatil con GPU compatible.
- Evaluacion comparativa de extractores de caracteristicas: XFeat presenta una arquitectura condensada que puede integrarse en experimentos de matching local.
- Educacion y demostraciones docentes de vision por computador: escenas reconstruidas en el navegador son faciles de compartir y verificar.
- Prototipos de AR/VR no comerciales: integracion en aplicaciones de investigacion que requieran poses de camara y nubes de puntos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamano del repositorio es de 0,2 GB, lo que sugiere un uso moderado de memoria, pero no se detalla por componente.
- GPU recomendadas: no disponible. La demo esta orientada a WebGPU, por lo que necesita un navegador y GPU con soporte WebGPU.
- Compatibilidad con GPU de consumo: previsiblemente si (al tratarse de una demo de navegador), aunque sin cifras oficiales.
- Despliegue: no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no es un LLM). Los ficheros `.bin` requieren cargadores propios que interpreten el formato descrito.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Splatpresso (conversion) | SfM / 3D vision | no disponible | no aplica | dinov3-license / no comercial | Hugging Face, formato propio |
| VGGT-µ v1.0 (original) | Estimacion 3D/poses | no disponible | no aplica | MIT (encoder DINOv3) | GitHub `davnords/VGGT-Mu` |
| XFeat (original) | Caracteristicas locales | no disponible | no aplica | Apache 2.0 | GitHub `verlab/accelerated_features` |
| VGGT-Ω (fuente de entrenamiento) | Estimacion 3D/poses | no disponible | no aplica | FAIR Noncommercial Research License | GitHub `facebookresearch/vggt-omega` |

## Limitaciones y advertencias

- Uso restringido a investigacion no comercial: VGGT-µ se entreno con salidas de VGGT-Ω, cuya licencia FAIR Noncommercial Research License limita el uso de esas salidas a investigacion no comercial.
- La DINOv3 License excluye, entre otros, usos militares.
- No es un modelo entrenado por el autor; cualquier mejora o soporte debe dirigirse a los repositorios originales.
- Formato de pesos propietario: requiere cargador especifico (cabecera JSON + datos alineados a 16 bytes); no es directamente compatible con frameworks estandar.
- Las matrices en `f16` pueden introducir perdida de precision numerica frente a los originales.
- No hay datos de benchmarks ni de precision/recall, por lo que no se puede afirmar calidad de reconstruccion sin evaluarla.
- Sin soporte de idiomas ni de tareas de lenguaje: no aplica a casos de NLP.
- Se recomienda verificar los ficheros con los SHA-256 publicados antes de su uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vollautomat/splatpresso
- VGGT-µ: https://github.com/davnords/VGGT-Mu
- XFeat: https://github.com/verlab/accelerated_features
- VGGT-Ω: https://github.com/facebookresearch/vggt-omega
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
- Licencias incluidas en el repo: `licenses/VGGT-Mu-LICENSE.txt`, `licenses/DINOv3-LICENSE.md`, `licenses/XFeat-LICENSE.txt`
