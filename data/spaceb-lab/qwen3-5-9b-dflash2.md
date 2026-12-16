# SpaceB-Lab/Qwen3.5-9B-DFlash2

## Resumen

Qwen3.5-9B-DFlash2 es un modelo borrador (draft model) para decodificacion especulativa sobre Qwen/Qwen3.5-9B, desarrollado por SpaceB-Lab (Melbourne, Australia). No es un modelo generativo autonomo: propone los siguientes tokens y el modelo objetivo Qwen3.5-9B los verifica, de modo que la salida final es siempre la del modelo objetivo y el borrador solo acelera la decodificacion.

Deriva de z-lab/Qwen3.5-9B-DFlash, al que se convirtio al formato DFlash2 (`DFlash2DraftModel`, el layout que carga Splash) y se reentreno sobre respuestas generadas por Qwen/Qwen3.5-9B ante prompts propios. Tiene 1,47 mil millones de parametros en BF16 (2,94 GB), 6 capas, hidden size 4096, FFN de 12288, 32 cabezas de query y 8 de KV, y una ventana deslizante de 2048 tokens; lee las capas 1, 5, 9, 13, 17, 21, 25 y 29 del modelo objetivo.

Su relevancia es practica: permite reducir la latencia de decodificacion de Qwen3.5-9B en despliegues con Splash sin alterar la distribucion de salida del modelo objetivo. La licencia Apache-2.0 y el hecho de que los datos de entrenamiento procedan del propio Qwen3.5-9B bajo la misma licencia facilitan su integracion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 (`DFlash2DraftModel`), transformer borrador de 6 capas con ventana deslizante de 2048 tokens |
| Parametros totales | 1.470.621.184 (1,47B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana deslizante de 2048 tokens |
| Tipos de cuantizacion | BF16 (el modelo se distribuye en BF16; no se documentan otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (layout DFlash2) |

## Arquitectura y entrenamiento

El modelo es un transformer borrador de 6 capas con hidden size 4096, FFN de 12288, 32 cabezas de query y 8 de KV, y atencion con ventana deslizante de 2048 tokens. Consume representaciones intermedias de las capas 1, 5, 9, 13, 17, 21, 25 y 29 de Qwen3.5-9B, lo que le permite predecir varios tokens futuros que el modelo objetivo valida en una sola pasada de verificacion. El formato de pesos es el layout DFlash2 que carga Splash (`DFlash2DraftModel`).

El entrenamiento parte de los pesos de z-lab/Qwen3.5-9B-DFlash (revision `5fc3b3d474760f18c516db87d84c37edbfd3ede6`), convertidos a la arquitectura DFlash2 y reentrenados sobre respuestas escritas por Qwen/Qwen3.5-9B ante prompts propios del autor, sin texto de datasets de terceros. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Qwen3.5-9B y sus fine-tunes.
- Verificacion delegada: cada token emitido procede del modelo objetivo, no del borrador.
- Aceleracion de decodificacion en el runtime Splash (soporte para Qwen3.5-9B en incoai/splash#1083).
- No es un modelo de chat ni de instrucciones por si mismo: no genera respuestas finales ni ejecuta razonamiento autonomo.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de pensamiento propias del borrador.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servido de Qwen3.5-9B con baja latencia: usar el borrador en Splash (`splash serve --model Qwen/Qwen3.5-9B --draft-model Qwen3.5-9B-DFlash2`) para reducir el tiempo por token en inferencia interactiva, manteniendo intacta la salida del modelo objetivo.
- Atencion al cliente en tiempo real: al acelerar la decodificacion de Qwen3.5-9B, se reduce la latencia percibida en conversaciones multi-turno sin cambiar la calidad de las respuestas.
- Generacion de codigo asistida en IDE: el borrador acelera la completacion de Qwen3.5-9B en editores y pipelines de CI/CD, donde la latencia de decodificacion es el cuello de botella.
- Despliegue en GPU de consumo: con el modelo objetivo cuantizado (por ejemplo, Q4_K_M en GGUF, como muestra la documentacion de Splash) y el borrador en BF16, el conjunto cabe en GPUs de gama alta de consumo.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: sirve como referencia para medir tasas de aceptacion y speedup frente a otros borradores o a decodificacion estandar.
- Inferencia por lotes con requisitos de SLA: en servicios con muchos usuarios concurrentes, el speedup de decodificacion permite atender mas peticiones por GPU sin reentrenar el modelo objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 2,94 GB en BF16, segun el tamano del repo y los pesos (1,47B parametros).
- VRAM adicional para el modelo objetivo Qwen3.5-9B: no disponible en la informacion proporcionada; depende de la cuantizacion elegida (la documentacion de Splash muestra un ejemplo con Q4_K_M en GGUF).
- GPU recomendadas: no se especifican en la informacion disponible; el despliegue documentado es via Splash.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el borrador por si solo ocupa menos de 3 GB en BF16, por lo que el limite real lo marca el modelo objetivo.
- Opciones de despliegue: Splash (runtime documentado, con soporte para Qwen3.5-9B en incoai/splash#1083). No se documentan vLLM, llama.cpp, Ollama ni TGI para este borrador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpaceB-Lab/Qwen3.5-9B-DFlash2 | 1,47B | ventana deslizante de 2048 tokens | Borrador DFlash2 para Qwen3.5-9B | Apache-2.0 | Hugging Face (66 descargas) |
| z-lab/Qwen3.5-9B-DFlash | no disponible | no disponible | Borrador DFlash original para Qwen3.5-9B | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B | no disponible | no disponible | Modelo objetivo | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre el borrador DFlash2 y el DFlash original en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona como borrador de Qwen3.5-9B y sus fine-tunes; no es utilizable como modelo generativo independiente.
- Requiere un runtime compatible con el formato DFlash2 (Splash con el soporte de Qwen3.5-9B); no se documenta compatibilidad con vLLM, llama.cpp u otros motores.
- La ventana deslizante de 2048 tokens limita el contexto que el borrador puede aprovechar al proponer tokens.
- No se documentan sesgos conocidos, tasas de alucinacion ni comportamiento multilingue del borrador; al verificar el modelo objetivo, la calidad final depende de Qwen3.5-9B.
- La licencia Apache-2.0 permite uso comercial, pero el modelo es un derivado modificado de z-lab/Qwen3.5-9B-DFlash y debe conservarse el aviso de licencia correspondiente.
- El modelo se creo y actualizo en diciembre de 2026 y cuenta con 66 descargas y 0 likes, por lo que su validacion en produccion es limitada.
- No se publican benchmarks de speedup ni tasas de aceptacion, por lo que el beneficio real de latencia debe medirse en el entorno de despliegue concreto.

## Enlaces

- Hugging Face: https://huggingface.co/SpaceB-Lab/Qwen3.5-9B-DFlash2
- Modelo base: https://huggingface.co/z-lab/Qwen3.5-9B-DFlash
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3.5-9B
- Runtime Splash: https://github.com/incoai/splash
- Soporte de Qwen3.5-9B en Splash: https://github.com/incoai/splash/pull/1083
- Paper DFlash: https://arxiv.org/abs/2602.06036
- Organizacion incoai: https://huggingface.co/incoai
- Organizacion z-lab: https://huggingface.co/z-lab
- Sitio del autor: https://spaceb.ai
- Contacto: hello@spaceb.ai
