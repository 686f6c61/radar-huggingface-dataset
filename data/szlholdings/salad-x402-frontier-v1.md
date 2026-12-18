# SZLHOLDINGS/salad-x402-frontier-v1

## Resumen

`salad-x402-frontier-v1` es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS sobre el modelo base `Qwen/Qwen3-1.7B`. No es un modelo completo: el repositorio contiene unicamente los pesos del adaptador (0,6 GB) y el tokenizador, y requiere cargar el modelo base Qwen3-1.7B en bfloat16 para funcionar. La model card lo describe como un artefacto interno del "estate" de SZL Holdings, marcado explicitamente como historico y superado ("historical/superseded frontier artifact").

El modelo resuelve, en la practica, un caso de fine-tuning ligero sobre un LLM pequeno de 1.700 millones de parametros con ventana de contexto larga (Qwen3-1.7B soporta hasta 32.768 tokens nativos, ampliables). Su relevancia es limitada: cero descargas, cero likes y una documentacion centrada en trazabilidad y gobernanza interna mas que en capacidades tecnicas. No se publican datos de entrenamiento, dataset, hiperparametros ni evaluaciones.

Para un desarrollador externo, el interes es principalmente como ejemplo de adaptador PEFT cargable con `peft` + `transformers`, no como modelo listo para produccion. La licencia Apache 2.0 del adaptador y del base permite uso comercial, pero la ausencia de benchmarks y de descripcion funcional hace imposible evaluar su calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador PEFT/LoRA |
| Parametros totales | No disponible para el adaptador; base Qwen3-1.7B con 1.700 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la card; el base Qwen3-1.7B soporta 32.768 tokens |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite bfloat16 y cuantizacion GGUF/AWQ via herramientas externas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT adapter, subcarpeta `final/`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-1.7B`, un transformer decoder-only con atencion por query/key/value agrupada, RoPE y mecanismo de "thinking mode" mediante etiquetas think. El adaptador es de tipo LoRA/PEFT segun los tags del repo (`peft`, `adapter`), pero la model card no especifica rango, modulos objetivo, learning rate, numero de pasos ni dataset de entrenamiento.

No hay informacion sobre el proceso de entrenamiento: ni tokens vistos, ni composicion del dataset, ni si hubo RLHF, DPO o SFT. La unica evidencia operativa es una "receipt" de carga y generacion ejecutada en CPU el 2026-12-08, cuyo ejemplo de salida es una etiqueta think seguida de "Okay, the user wants me", lo que sugiere que el adaptador preserva el modo de razonamiento del base pero no aporta evidencia de calidad. El autor declara un escaneo de secretos sobre el repositorio y el historial git con cero hallazgos.

## Capacidades

- Generacion de texto autoregresiva heredada del base Qwen3-1.7B.
- Modo de razonamiento con etiquetas think (visible en el ejemplo de generacion de la card).
- Soporte multilingue heredado del base (Qwen3 cubre decenas de idiomas), aunque la card no lo documenta.
- Capacidad de codigo y matematicas limitada por el tamano del base (1.7B).
- No se documenta soporte de tool calling, function calling, agentes ni vision.
- No hay capacidades especiales declaradas por el autor del adaptador.

## Casos de uso

- Pruebas de integracion PEFT: el adaptador sirve como ejemplo reproducible para validar pipelines de carga con `peft.PeftModel.from_pretrained` y subcarpeta `final/`, util en CI de equipos que despliegan adaptadores LoRA.
- Experimentacion academica con fine-tuning ligero: permite estudiar el efecto de un adaptador sobre Qwen3-1.7B sin entrenar desde cero, aunque sin dataset documentado la reproducibilidad es nula.
- Generacion de texto en CPU para prototipos: la verificacion del autor se ejecuto en CPU, por lo que el conjunto base+adaptador es viable en entornos sin GPU para demos de baja latencia y bajo throughput.
- Base para comparativas de adaptadores: al ser un artefacto historico marcado como superado, puede usarse como punto de referencia en evaluaciones internas de la linea "frontier" del autor.
- Despliegue en el ecosistema SZL Holdings: integracion con el indice `commander-bridge` y la scorecard de gobernanza del autor, relevante solo dentro de esa organizacion.
- Evaluacion de riesgos de cadena de suministro: util para auditar como se documentan (o no) adaptadores publicados sin benchmarks, dataset ni evaluaciones, en ejercicios de due diligence de modelos open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Qwen3-1.7B en bfloat16 ocupa aproximadamente 3,4 GB de pesos; con overhead de activaciones y KV cache, entre 4 y 6 GB para contextos moderados. El adaptador anade decenas de MB.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4090) para bfloat16; A100/H100 no son necesarias.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y similares. Tambien en CPU, segun la verificacion del autor.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado); el adaptador puede fusionarse con el base y exportarse a GGUF para llama.cpp u Ollama, o servirse con vLLM/TGI tras fusionar pesos (no documentado por el autor).
- Latencia y throughput estimados: no disponibles. La unica referencia es una generacion ejecutada en CPU sin metricas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| salad-x402-frontier-v1 (adaptador sobre Qwen3-1.7B) | Base 1.7B + LoRA | No disponible (base 32K) | Apache 2.0 | Publico, 0 descargas | Sin benchmarks ni dataset |
| Qwen/Qwen3-1.7B | 1.7B | 32.768 tokens | Apache 2.0 | Publico, ampliamente usado | Modelo base con benchmarks publicados |
| Llama 3.2 1B | 1.2B | 128K tokens | Llama 3.2 Community | Publico | Alternativa de tamano similar con licencia restrictiva |
| Gemma 2 2B | 2.6B | 8K tokens | Gemma Terms | Publico | Contexto mas corto, licencia con condiciones |

El adaptador no aporta ventajas medibles frente a usar Qwen3-1.7B directamente; la comparativa relevante es con el base, que si dispone de evaluaciones y documentacion completa.

## Limitaciones y advertencias

- Modelo marcado por el propio autor como historico y superado; no se recomienda su uso en produccion.
- Cero descargas y cero likes: no hay evidencia de uso ni validacion externa.
- Ausencia total de datos de entrenamiento, dataset, hiperparametros y evaluaciones; imposible reproducir o auditar su comportamiento.
- Riesgo de alucinacion heredado de un base de 1.7B, acentuado por la falta de evaluacion del adaptador.
- Idiomas soportados no documentados; el multilingueismo depende exclusivamente del base.
- La licencia Apache 2.0 permite uso comercial, pero la falta de documentacion funcional traslada todo el riesgo al usuario.
- La model card contiene referencias internas ("estate", "ouroboros lap108", "measured truth doctrine") sin trazabilidad publica verificable fuera del ecosistema del autor.
- No hay garantia de que el adaptador no degrade capacidades del base; el unico ejemplo de salida publicado es un fragmento truncado.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-x402-frontier-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Indice de gobernanza del autor: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Repositorio del autor: https://github.com/szl-holdings
- Logs de auditoria referenciados: https://huggingface.co/SZLHOLDINGS/wave-logs
