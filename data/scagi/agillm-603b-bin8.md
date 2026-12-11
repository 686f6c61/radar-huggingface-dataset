# ScAGI/AGILLM-603B-bin8

## Resumen

AGILLM-603B-bin8 es un paquete de pesos de inferencia publicado por ScAGI en Hugging Face. No se trata de un modelo en el sentido convencional, sino de una copia exacta en formato de empaquetado binario de 1 bit (sign pack) de un checkpoint intermedio del entrenamiento de un modelo MoE denominado `agillm128b-moe-local-v1`, correspondiente al paso 6234. El repositorio contiene 603.471.216.640 pesos binarios, lo que sugiere una arquitectura de mezcla de expertos de gran escala con pesos de 1 bit.

El interés del artefacto reside en su enfoque extremo de cuantización: los pesos se almacenan como signos de 1 bit, lo que reduce el espacio ocupado a 75,84 GB para los ficheros `model_bits.bin` y `table_bits.bin`, dentro de un repositorio total de 422,3 GB. El paquete incluye además `ckpt.pt` con el estado en coma flotante de pequeño tamano y `trainer_source.py`, un programa único que hace las veces de entrenador y de motor de inferencia.

La información publicada es muy limitada: no se declaran licencia, idiomas, pipeline ni resultados de benchmarks, y el repositorio no tiene descargas ni interacciones. La model card indica que el pack es exacto para inferencia pero no contiene los latentes int8 nativos, por lo que reanudar el entrenamiento desde él constituye un reinicio en caliente (warm restart) y no una continuación exacta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) binaria, segun la model card (`agillm128b-moe-local-v1`) |
| Parametros totales | 603.471.216.640 pesos binarios (603B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos binarios de 1 bit (sign pack); latentes int8 nativos no incluidos en el pack |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `model_bits.bin` y `table_bits.bin` (1-bit sign pack), `ckpt.pt` (estado en coma flotante), `trainer_source.py` |

## Arquitectura y entrenamiento

La model card identifica el modelo subyacente como `agillm128b-moe-local-v1`, una arquitectura de mezcla de expertos con pesos binarios de 1 bit. El pack corresponde al paso de entrenamiento 6234 y contiene un empaquetado exacto de los signos de los pesos. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento.

El detalle tecnico mas relevante es el formato: los pesos se almacenan como signos de 1 bit, lo que implica un esquema de cuantizacion extrema tipo BitNet o similar, aunque la model card no lo confirma explicitamente. El pack no incluye los latentes int8 nativos del entrenamiento, de modo que la reanudacion del entrenamiento desde este artefacto es un warm restart. El layout y el uso del formato se documentan en el `README.md` del directorio `packs/step000006234/`, que no se ha proporcionado en la informacion disponible.

## Capacidades

- Generacion de texto: no se documentan capacidades especificas en la informacion disponible.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

La unica capacidad verificable a partir de la informacion es la de ejecutar inferencia mediante `trainer_source.py`, el programa incluido en el pack, y la de servir como punto de partida para un warm restart del entrenamiento.

## Casos de uso

- Investigacion sobre cuantizacion binaria extrema: el pack permite estudiar el comportamiento de un MoE de 603B con pesos de 1 bit sin necesidad de reproducir el entrenamiento completo, cargando los ficheros `model_bits.bin` y `table_bits.bin` con el `trainer_source.py` incluido.
- Reproducibilidad de checkpoints intermedios: al ser un empaquetado exacto de inferencia del paso 6234, sirve para verificar que una implementacion de inferencia reproduce las salidas del entrenamiento original.
- Analisis de escalado de MoE binarios: los 603.471.216.640 pesos permiten estudiar el comportamiento de un modelo de gran escala con representacion de 1 bit en terminos de memoria y latencia.
- Reanudacion de entrenamiento en caliente: el pack puede usarse como punto de partida para continuar el entrenamiento, asumiendo la perdida de los latentes int8 nativos y la consiguiente degradacion respecto a una reanudacion exacta.
- Desarrollo de kernels y runtimes para pesos binarios: el formato de sign pack y el programa de inferencia sirven como referencia para implementar kernels de multiplicacion binaria en hardware convencional.
- Auditoria de artefactos de modelos: los ficheros `SHA256SUMS` permiten verificar la integridad del pack y auditar la cadena de custodia de un checkpoint de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos binarios ocupan 75,84 GB (`model_bits.bin` y `table_bits.bin`), a lo que hay que sumar el estado en coma flotante de `ckpt.pt` y las activaciones, no cuantificadas en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el volumen de pesos, se requiere al menos una GPU con 80 GB de memoria (A100, H100) para cargar los pesos binarios, sin contar activaciones ni estado adicional.
- Cabe en GPU de consumo: no, los 75,84 GB de pesos binarios exceden la VRAM de cualquier GPU de consumo actual (maximo 24 GB en RTX 4090).
- Opciones de despliegue: el pack incluye `trainer_source.py` como programa de inferencia; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (MoE binario de gran escala) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican condiciones de uso comercial ni de redistribucion, lo que impide evaluar su viabilidad en produccion.
- Idiomas no declarados: se desconoce la cobertura linguistica del modelo.
- Ausencia de benchmarks: no hay evidencia publicada de calidad en tareas de generacion, razonamiento o codigo.
- Formato no estandar: los pesos binarios requieren el `trainer_source.py` incluido o una implementacion compatible; no hay soporte documentado en runtimes convencionales.
- Reanudacion de entrenamiento no exacta: al faltar los latentes int8 nativos, continuar el entrenamiento desde el pack es un warm restart con posible degradacion.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados en la informacion disponible.
- Repositorio sin actividad: cero descargas y cero likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Fecha de creacion futura (2026-11-09): conviene verificar la autenticidad y procedencia del artefacto antes de cualquier uso.

## Enlaces

- Hugging Face: https://huggingface.co/ScAGI/AGILLM-603B-bin8
- Directorio del pack: `packs/step000006234/` dentro del repositorio (README con formato y uso)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
