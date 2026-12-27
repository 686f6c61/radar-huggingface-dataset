# RJTPP/scot0500s-qwen3-4b-a-masklong

## Resumen

`RJTPP/scot0500s-qwen3-4b-a-masklong` es un adaptador LoRA (PEFT) montado sobre el modelo base cuantizado en 4 bits `unsloth/Qwen3-4B-unsloth-bnb-4bit`, es decir, una variante de Qwen3 de 4.000 millones de parametros. Lo publica el usuario RJTPP en Hugging Face y su proposito declarado es implementar SA-CoT ("self-declared effort tier, then reasoning at that tier"): el modelo declara primero un nivel de esfuerzo y despues razona en consecuencia.

El adaptador se ha entrenado sobre el split `sft` del dataset `RJTPP/adapt-v2-reclassify`, tarea 015, con 6.437 filas derivadas de la tarea 013 (filas de control A de la tarea 008, deduplicadas, con plantilla de etiquetas think inyectada y analisis en FP8), y sin calculo de perdida sobre el razonamiento de las 2.415 filas "Long". La receta es comun al resto de adaptadores de la familia `scot0500s`: QLoRA con rango 16 y una epoca.

Es relevante como pieza experimental de investigacion sobre control del esfuerzo de razonamiento en modelos pequenos, pero no cuenta con descargas, likes, licencia declarada ni metricas publicadas, por lo que su evaluacion practica queda limitada a lo que pueda reproducirse localmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3-4B (transformer) |
| Parametros totales | No disponible (adaptador LoRA; el base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion del adaptador |
| Tipos de cuantizacion | Base en 4 bits (bnb-4bit via Unsloth); adaptador en safetensors |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT/LoRA), repo de ~0,1 GB |

## Arquitectura y entrenamiento

El repositorio contiene unicamente pesos de adaptador LoRA de rango 16 (QLoRA), entrenados durante 1 epoca sobre el modelo base `unsloth/Qwen3-4B-unsloth-bnb-4bit`. El objetivo de entrenamiento es la tarea SA-CoT: el modelo emite una declaracion explicita de nivel de esfuerzo y luego desarrolla el razonamiento ajustado a ese nivel, con una plantilla de etiquetas think inyectada en los datos.

El dataset de entrenamiento es el split `sft` de `RJTPP/adapt-v2-reclassify` (tarea 015), con 6.437 filas: filas de control A de la tarea 013 (a su vez derivadas de las filas deduplicadas de la tarea 008), plantilla de etiquetas think inyectada y analisis en FP8. Detalle tecnico relevante: no se aplica perdida sobre el razonamiento de las 2.415 filas etiquetadas como "Long", de modo que esas filas solo supervisan el resto de la secuencia. No se documenta el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con declaracion previa de nivel de esfuerzo (SA-CoT).
- Razonamiento de longitud variable controlado por el propio modelo, segun la receta de entrenamiento.
- Capacidad de seguir plantillas con etiquetas think inyectadas.
- Capacidades heredadas de Qwen3-4B (generacion, codigo, matematicas, multilingue) sujetas a verificacion, ya que el adaptador solo modifica el comportamiento entrenado.
- Soporte de tool calling, agentes y vision: no disponible en la informacion proporcionada.
- Idiomas: no disponible.

## Casos de uso

- Clasificacion adaptativa de esfuerzo en pipelines de razonamiento: el modelo decide primero el nivel de esfuerzo y lo aplica, lo que permite auditar y filtrar consultas que no requieren cadenas largas.
- Investigacion sobre control de coste de inferencia: al separar la declaracion de nivel del razonamiento, se pueden truncar o redirigir respuestas segun el presupuesto disponible.
- Evaluacion academica de tecnicas SA-CoT: el adaptador sirve como punto de comparacion reproducible frente a otros adaptadores `scot0500s` con la misma receta.
- Prototipado de asistentes con presupuesto de tokens: util para experimentos donde las respuestas cortas y las largas deben coexistir bajo una misma politica.
- Analisis comparativo de datasets de entrenamiento: el uso de 6.437 filas reetiquetadas permite estudiar el efecto de la clasificacion de esfuerzo en el comportamiento del modelo.
- Experimentacion local en GPU de consumo: el adaptador de ~0,1 GB se puede cargar sobre el base 4-bit en tarjetas de gama media para iterar rapidamente.
- Generacion de datos sinteticos con etiquetas think estandarizadas, aprovechando la plantilla inyectada en el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen3-4B en 4 bits (bnb-4bit) requiere del orden de 3-4 GB de VRAM en inferencia; el adaptador LoRA anade un consumo marginal (~0,1 GB en disco, muy poco en memoria). Cifras orientativas, no confirmadas en la model card.
- GPU recomendadas: no disponible; por tamano, cualquier GPU con >=8 GB de VRAM deberia poder cargar el base 4-bit.
- GPU de consumo: probablemente compatible con RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4090; no verificado.
- Despliegue: al ser PEFT, el flujo natural es Transformers con PEFT mas bitsandbytes (require Bentley/Unsloth). No hay confirmacion de conversion a GGUF ni de soporte en Ollama, vLLM o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RJTPP/scot0500s-qwen3-4b-a-masklong | LoRA sobre 4B | No disponible | No disponible | Repo HF, 0 descargas |
| unsloth/Qwen3-4B-unsloth-bnb-4bit (base) | 4B (4-bit) | No disponible | No disponible | Repo HF publico |
| Otros adaptadores `scot0500s` de RJTPP | LoRA sobre 4B | No disponible | No disponible | Repo HF (misma receta) |
| Qwen3-4B original | 4B | No disponible | No disponible | Repo HF oficial |

No hay datos de rendimiento ni benchmarks para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- No hay licencia declarada en la informacion disponible: no se puede asumir uso comercial sin consultar al autor y al modelo base.
- Cero descargas y cero "likes": sin validacion comunitaria ni evidencia de calidad fuera del propio autor.
- No se publican benchmarks, ni evaluaciones, ni detalles de contexto, idioma o herramientas.
- El entrenamiento omite la perdida sobre el razonamiento de las 2.415 filas "Long", lo que puede producir cadenas de razonamiento no supervisadas en esos casos.
- El adaptador depende de un modelo base cuantizado en 4 bits; cambiar el base o la cuantizacion puede degradar el comportamiento.
- Riesgo de sesgo y alucinacion no evaluado; al ser un experimento de investigacion, no se recomienda en produccion sin validacion propia.
- No se documenta soporte de tool calling ni de agentes; no asumir esas capacidades.
- La etiqueta `region:us` y la ausencia de idiomas declarados impiden confirmar cobertura multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/RJTPP/scot0500s-qwen3-4b-a-masklong
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-unsloth-bnb-4bit
- Dataset de entrenamiento (referenciado en la model card, no verificado): RJTPP/adapt-v2-reclassify
