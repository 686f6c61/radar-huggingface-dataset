# reaperdoesntknow/delta

## Resumen
delta es un checkpoint de lenguaje de la familia TAMELM, publicado por el usuario reaperdoesntknow en Hugging Face. Se trata de un modelo de investigacion con arquitectura propia (`tamelm_two_axis`) que combina atencion enrutada, atencion de profundidad y una mezcla de expertos (MoE) sin descarte de tokens. El repositorio incluye los pesos, la configuracion, el tokenizador y el codigo de implementacion (`modeling_tamelm.py`), con un total declarado de 410.256.184 parametros en los metadatos del Hub.

El modelo ocupa 4,9 GB en el repositorio y declara una longitud maxima de secuencia de 1024 tokens y un vocabulario de 49152 entradas. Su interes es principalmente arquitectonico: explora una configuracion concreta de atencion y MoE en 28 capas, y sirve como base para estudiar esa implementacion, no como un modelo listo para produccion. La model card advierte explicitamente de que no hay receta de entrenamiento ni evaluacion reproducible publicadas.

No se declara licencia, idiomas, regimen de entrenamiento ni resultados de benchmarks, por lo que cualquier uso en aplicaciones reales exige verificacion independiente y contactar con el autor para confirmar los terminos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAMELM (`tamelm_two_axis`), transformers con codigo propio; 28 capas, dimension de embedding 512, 16 cabezas de consulta y 2 de clave/valor |
| Parametros totales | 410.256.184 (metadatos del Hub) |
| Parametros activos | no disponible (MoE con 4 expertos y top-k 2; dimension oculta de experto 2048, pero sin recuento activo publicado) |
| Longitud de contexto | 1024 tokens (maximo configurado) |
| Tipos de cuantizacion | no disponible (dtype configurado en float32; no se publican artefactos cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors, con codigo custom (`modeling_tamelm.py`), `config.json` y tokenizador incluidos |

Otros datos de configuracion: modo de profundidad `attention`, dimension de profundidad 512, 4 cabezas de profundidad, 16 slots de profundidad, backend de atencion `flex`, backend de expertos `grouped`, version de Transformers registrada 5.5.0 y `use_cache` en `false`.

## Arquitectura y entrenamiento
El modelo se construye sobre una arquitectura TAMELM de dos ejes con 28 capas y dimension de embedding 512. Incluye atencion enrutada, atencion de profundidad (con 4 cabezas, dimension 512 y 16 slots) y una mezcla de expertos dropless con 4 expertos, seleccion top-k de 2 y dimension oculta de 2048 por experto. La implementacion incorpora alternativas densas de referencia y aceleracion opcional mediante CUDA FlexAttention y Triton grouped-GEMM, cuya compatibilidad depende del runtime, el hardware y las versiones instaladas.

No hay informacion sobre el conjunto de datos de entrenamiento, el numero de tokens procesados, la composicion del corpus, tecnicas de ajuste como RLHF o DPO, la duracion del entrenamiento ni los criterios de seleccion de checkpoints. La model card indica que tampoco existe un informe de evaluacion reproducible que acompane al repositorio.

## Capacidades
- Generacion de texto autoregresiva mediante una interfaz compatible con `AutoModelForCausalLM` de Transformers.
- Ejecucion de una arquitectura experimental de mezcla de expertos con enrutado top-2 sobre 4 expertos.
- Uso de atencion enrutada y atencion de profundidad segun la configuracion publicada.
- Soporte de atencion FlexAttention y grouped-GEMM en CUDA cuando el entorno lo permite.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No se documentan capacidades de vision, audio ni modalidades distintas del texto.
- No se ha declarado cobertura multilingue; se desconoce el idioma de entrenamiento.

## Casos de uso
- Investigacion sobre arquitecturas nuevas: comprobar el comportamiento de la atencion enrutada, la atencion de profundidad y el MoE dropless con 4 expertos y top-2 en un modelo de 410 millones de parametros.
- Reproduccion de configuraciones MoE pequenas: servir como referencia para experimentar con recuentos reducidos de expertos y evaluar el coste de memoria.
- Estudio de implementaciones custom en Transformers: analizar el codigo `modeling_tamelm.py` y su mapeo `auto_map` para entender como se integra una arquitectura no estandar.
- Pruebas de carga y compatibilidad de backends: verificar que el checkpoint carga con el codigo propio y que los caminos de FlexAttention y grouped-GEMM funcionan en el hardware disponible.
- Generacion de texto de corta longitud: probar los pesos en prompts de hasta 1024 tokens en un entorno de laboratorio con evaluacion manual, dado que no hay datos de calidad.
- Desarrollo de evaluaciones propias: usar el modelo como objeto de benchmarks de sesgo, memorizacion y seguridad, ya que el autor no publica metricas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: con 410 millones de parametros en float32, los pesos ocupan aproximadamente 1,6 GB; el repositorio completo (4,9 GB) incluye artefactos adicionales. No se publican variantes cuantizadas.
- En memoria de ejecucion hay que anadir estados intermedios de atencion y del MoE, por lo que conviene disponer de holgura por encima del peso puro.
- GPU recomendadas: no hay recomendaciones del autor. El modelo cabe teoricamente en GPUs consumer modestas por tamano, pero el uso de FlexAttention y Triton grouped-GEMM depende de que existan kernels compatibles en la GPU y en la version de CUDA instalada.
- Compatibilidad consumer: no verificada; no se ha validado una receta de carga y generacion completa.
- Opciones de despliegue: Transformers con `trust_remote_code` y codigo propio del repositorio. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el soporte para codigo custom en esos runtimes no esta garantizado.
- Latencia y throughput: no disponibles. La configuracion fija `use_cache` en `false`, lo que empeora el rendimiento en generacion autoregresiva salvo que se modifique.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Benchmarks |
|---|---|---|---|---|---|
| delta (reaperdoesntknow) | 410 M | 1024 | no disponible | Hugging Face, codigo custom | no disponibles |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay informacion suficiente en la fuente para establecer comparaciones cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias
- No se declara licencia en el repositorio; redistribucion y uso comercial requieren confirmacion con el propietario.
- No hay receta de entrenamiento especificada: se desconocen datasets, licencias de datos, numero de tokens y duracion.
- No existen resultados de benchmarks ni evaluaciones comparativas que respalden calidad o rendimiento.
- Riesgo de alucinacion y de contenido incorrecto, sesgado o inseguro, propio de un modelo sin evaluacion publicada.
- La longitud de contexto de 1024 tokens es una configuracion, no una calidad de contexto largo demostrada.
- El modelo requiere ejecucion de codigo remoto (`trust_remote_code`), con el riesgo asociado; conviene fijar una revision del repositorio.
- La version de Transformers registrada (5.5.0) es metadato de exportacion, no un bloqueo de dependencias completamente probado.
- Los backends FlexAttention y Triton grouped-GEMM solo funcionan con entorno, hardware y paquetes compatibles.
- `use_cache` esta desactivado en la configuracion publicada, lo que penaliza la generacion de secuencias largas.
- No se conoce el soporte idiomatico, ni en que idiomas el modelo tiene competencia real.
- Existen numerosas configuraciones certificadas por el autor bajo la misma familia TAMELM; cada checkpoint debe evaluarse por separado.

## Enlaces
- [Modelo en Hugging Face](https://huggingface.co/reaperdoesntknow/delta)
- [Archivos del repositorio](https://huggingface.co/reaperdoesntknow/delta/tree/main)
- [Configuracion publicada](https://huggingface.co/reaperdoesntknow/delta/blob/main/config.json)
- [Implementacion del modelo](https://huggingface.co/reaperdoesntknow/delta/blob/main/modeling_tamelm.py)
