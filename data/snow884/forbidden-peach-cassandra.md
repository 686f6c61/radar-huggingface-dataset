# snow884/forbidden-peach-cassandra

## Resumen

Cassandra es un LoRA de personaje entrenado sobre el modelo base Wan-AI/Wan2.2-T2V-A14B, un modelo de generacion de video texto-a-video de la familia Wan 2.2. Lo publica el usuario snow884 en Hugging Face y esta disenado para generar videos de un personaje concreto (Cassandra) a partir de prompts de texto, usando la palabra clave de activacion `fpchr1cassandra`. El entrenamiento se ha realizado con material de la plataforma Forbidden Peach, segun indica la model card.

El repositorio incluye dos ficheros de adaptador correspondientes a los expertos de bajo ruido y alto ruido de Wan 2.2, junto con un retrato y el video fuente. Es un adaptador de nicho, sin descargas ni likes en el momento de la consulta, orientado a la generacion de video con identidad de personaje consistente sobre el modelo base Wan2.2-T2V-A14B.

Por su naturaleza de LoRA sobre un modelo de video de gran tamano, su relevancia es limitada fuera del caso de uso concreto de generacion de video de personaje; no obstante, sirve como ejemplo de adaptacion ligera (LoRA) sobre modelos de difusion de video de nueva generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Wan-AI/Wan2.2-T2V-A14B (modelo de difusion texto-a-video) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a un modelo de difusion de video) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | no disponible (la model card indica ficheros de los expertos low-noise y high-noise de Wan 2.2) |

## Arquitectura y entrenamiento

Se trata de un LoRA de personaje, es decir, un adaptador de bajo rango que se aplica sobre el modelo base Wan-AI/Wan2.2-T2V-A14B. Wan 2.2 es un modelo de generacion de video texto-a-video con arquitectura de difusion y un esquema de dos expertos (high-noise y low-noise), y este repositorio proporciona adaptadores para ambos expertos, segun la model card.

No se dispone de informacion sobre el numero de pasos de entrenamiento, el dataset empleado (mas alla de la referencia al material de Forbidden Peach), la resolucion o duracion de los clips de entrenamiento, ni sobre tecnicas de regularizacion o ajuste fino empleadas. La unica innovacion destacable es el uso de un trigger especifico (`fpchr1cassandra`) para activar la identidad del personaje en la generacion.

## Capacidades

- Generacion de video texto-a-video condicionada por un LoRA de personaje sobre Wan2.2-T2V-A14B.
- Consistencia de identidad del personaje Cassandra mediante la palabra clave `fpchr1cassandra`.
- Soporte de los dos expertos de Wan 2.2 (low-noise y high-noise) mediante ficheros separados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni multilingues propias del adaptador.
- No se documenta modo de pensamiento ni capacidades especiales adicionales.

## Casos de uso

- Generacion de clips de video de un personaje concreto: el LoRA permite mantener la identidad de Cassandra en distintas escenas a partir de prompts de texto, usando el trigger `fpchr1cassandra` sobre Wan2.2-T2V-A14B.
- Prototipado de contenido narrativo: creadores que necesiten planos cortos de un personaje recurrente pueden generar variaciones de escena sin reentrenar el modelo base.
- Pruebas de concepto de pipelines texto-a-video: sirve para evaluar como se comporta un LoRA de personaje sobre los dos expertos de Wan 2.2 en un entorno de generacion de video.
- Experimentacion en investigacion sobre adaptadores de bajo rango en modelos de difusion de video: el repositorio ofrece un caso real de LoRA aplicado a un modelo de video de gran tamano.
- Generacion de material de referencia para animatic o storyboard: los clips generados pueden usarse como base visual en fases tempranas de produccion.
- Evaluacion comparativa de adaptadores de personaje: permite comparar la fidelidad de identidad frente a otros LoRA entrenados sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Wan2.2-T2V-A14B y de la resolucion y duracion del video generado.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: no disponible en la informacion proporcionada (el adaptador debe cargarse sobre el modelo base Wan2.2-T2V-A14B en el framework compatible con Wan 2.2).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros LoRA de personaje comparables ni resultados de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia "other": las condiciones de uso comercial no estan detalladas en la informacion disponible y deben consultarse en el repositorio y en la licencia del modelo base Wan2.2-T2V-A14B.
- El adaptador depende del modelo base Wan-AI/Wan2.2-T2V-A14B; no es un modelo autonomo y requiere cargar dicho base para funcionar.
- La model card vincula el entrenamiento a material de la plataforma Forbidden Peach; el contenido y las condiciones de ese material pueden afectar al uso permitido del adaptador.
- No hay informacion sobre sesgos, riesgo de alucinacion visual, limites de resolucion o duracion, ni sobre el comportamiento del LoRA fuera del trigger especifico.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay evidencia publica de validacion por la comunidad.
- No se documentan idiomas soportados ni restricciones de contexto (no aplican a un modelo de difusion de video, pero tampoco se detallan limitaciones de prompts).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/snow884/forbidden-peach-cassandra
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Pagina del LoRA en Forbidden Peach: https://forbiddenpeach.adamland.net/browse/loras/22e4efb0-def1-44aa-ba88-b4762dc800a1
- Fuente del personaje en Forbidden Peach: https://forbiddenpeach.adamland.net/browse/v/01d81b22-6df7-4693-b2af-c6b2bcff93ea
- Plataforma Forbidden Peach: https://forbiddenpeach.adamland.net
