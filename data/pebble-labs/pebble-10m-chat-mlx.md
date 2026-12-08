# pebble-labs/Pebble-10M-Chat-MLX

## Resumen

Pebble-10M-Chat-MLX es un modelo de lenguaje de pequeno tamano (11.068.176 parametros, aproximadamente 11 millones) publicado por el usuario pebble-labs en Hugging Face. Se trata de un fine-tune del modelo bascilly-ai/Pebble-10M-Chat-MLX, que a su vez pertenece a la familia "Pebble" de bascilly AI. La model card es extremadamente escueta: unicamente indica la licencia Apache 2.0, los tags pebble, mamba2 y bascilly-ai, y atribuye el credito del modelo base a bascilly AI.

El tag mamba2 sugiere que la arquitectura subyacente no es un transformer clasico sino un modelo de espacio de estados (SSM) de la familia Mamba 2, aunque la informacion proporcionada no permite confirmarlo con detalle. El sufijo MLX indica que los pesos estan preparados para el framework MLX de Apple, orientado a inferencia en silicio de Apple (chips M-series).

Por su escala (11 millones de parametros) y por la ausencia de documentacion tecnica, benchmarks o descripcion de datos de entrenamiento, el modelo debe considerarse un experimento o una publicacion de referencia mas que un modelo listo para produccion. Es relevante ahora unicamente como ejemplo de fine-tune minimo sobre arquitecturas SSM y como artefacto para pruebas en el ecosistema MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba 2 (segun tag de la model card; no confirmado en detalle) |
| Parametros totales | 11.068.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con custom_code; orientado a MLX) |

## Arquitectura y entrenamiento

La unica informacion disponible sobre la arquitectura es el tag mamba2 incluido en la model card, que apunta a un modelo de espacio de estados selectivo de segunda generacion en lugar de un transformer con atencion completa. El identificador del repositorio incluye el sufijo MLX, lo que indica que los pesos estan empaquetados para el framework MLX de Apple. El tag custom_code implica que la carga del modelo requiere codigo personalizado (probablemente la implementacion de Mamba 2 para MLX) y no funciona con un AutoModel generico sin ese codigo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la presencia de fases de RLHF o DPO, ni sobre innovaciones tecnicas adicionales. El modelo base declarado es bascilly-ai/Pebble-10M-Chat-MLX, del que tampoco se aportan detalles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional: el nombre "Chat" sugiere un ajuste para dialogo, aunque no se documenta el formato de prompt ni las etiquetas de turno.
- Razonamiento y codigo: no disponible; no hay evidencia de capacidades especificas en estas areas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; la model card no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion en MLX: los pesos estan preparados para inferencia en Apple Silicon mediante MLX.

## Casos de uso

- Pruebas de integracion de Mamba 2 en MLX: el modelo sirve para validar pipelines de carga y generacion con custom_code en entornos Apple Silicon antes de escalar a modelos mayores de la misma familia.
- Experimentacion academica con SSM de muy bajo coste: con 11 millones de parametros, permite estudiar el comportamiento de un modelo Mamba 2 ajustado para chat sin necesidad de GPU dedicada.
- Prototipado de interfaces conversacionales offline: al caber holgadamente en memoria unificada de un Mac, puede usarse como chatbot de demostracion en local sin conexion.
- Benchmarking de tooling MLX: util para medir latencia de carga, throughput de decodificacion y compatibilidad de custom_code en distintas versiones de MLX.
- Fine-tuning educativo: su tamano minimo permite reproducir el proceso de ajuste conversacional en un portatil y comparar con el modelo base.
- Evaluacion de riesgos de modelos diminutos: sirve como caso de estudio sobre alucinacion y limites de calidad en modelos de juguete antes de desplegar sistemas mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precision completa (11 millones de parametros en FP32 equivalen a unos 44 MB de pesos); en FP16, unos 22 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria es suficiente; el modelo esta pensado para Apple Silicon via MLX.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo moderna (RTX 3050 o superior) y en cualquier Mac con chip M-series.
- Opciones de despliegue: MLX (formato nativo del repositorio); llama.cpp, Ollama, vLLM o TGI no estan confirmados para esta arquitectura y requeririan soporte de Mamba 2 y del custom_code.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pebble-10M-Chat-MLX | 11.068.176 | no disponible | Apache 2.0 | Hugging Face (MLX) |
| bascilly-ai/Pebble-10M-Chat-MLX (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de ~10M parametros (p. ej. modelos tipo TinyStories) | ~10M | variable | variable | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Con 11 millones de parametros, la capacidad de razonamiento, el conocimiento factual y la coherencia en conversaciones largas son muy limitados; es esperable una tasa alta de alucinacion.
- No se documentan sesgos conocidos, pero al no describirse el dataset de entrenamiento no es posible evaluar sesgos de genero, raza, idioma o dominio.
- No se declaran idiomas soportados; el comportamiento fuera del ingles (si el ajuste fue en ingles) es impredecible.
- La longitud de contexto es desconocida, lo que impide garantizar el manejo de conversaciones multi-turno extensas.
- Requiere custom_code para cargarse; la compatibilidad con versiones futuras de MLX no esta garantizada.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la falta de documentacion y de evaluacion hace desaconsejable su uso en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pebble-labs/Pebble-10M-Chat-MLX
- Modelo base: https://huggingface.co/bascilly-ai/Pebble-10M-Chat-MLX
- Framework MLX: https://github.com/ml-explore/mlx
- Paper de Mamba 2: no disponible en la informacion proporcionada
- Repositorio o blog de bascilly AI: no disponible en la informacion proporcionada
