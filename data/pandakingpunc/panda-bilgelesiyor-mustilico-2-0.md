# pandakingpunc/panda-bilgelesiyor-mustilico-2.0

## Resumen

Panda Bilgeleşiyor — Mustilico 2.0 es un adaptador LoRA experimental publicado por el usuario pandakingpunc sobre el modelo base Qwen3-1.7B (en su variante cuantizada en 4 bits de Unsloth). Se trata de un ajuste fino ligero (r=8, alpha=16) entrenado durante 3 épocas sobre un conjunto de datos conversacional en turco e inglés de 521 ejemplos, con el objetivo de dotar al modelo de una personalidad de asistente conversacional en turco.

El propio autor lo describe explícitamente como un proyecto de entretenimiento, separado de su serie "Megazeka" orientada a tareas serias, y advierte de que no debe usarse en producción ni en aplicaciones críticas. El adaptador ocupa 34,9 MB y se distribuye como pesos PEFT en formato safetensors, con licencia MIT.

Su relevancia es limitada desde el punto de vista técnico: sirve como ejemplo reproducible de ajuste fino QLoRA de bajo coste (10 minutos en una RTX 4060 de 8 GB) y como caso de estudio de adaptación de idioma y estilo conversacional sobre un modelo pequeño de 1,7 mil millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con adaptador LoRA (PEFT) |
| Parametros totales | 1,7 mil millones en el modelo base; adaptador LoRA de 34,9 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso emplea `max_seq_length=2304` |
| Tipos de cuantizacion | Modelo base cargado en 4 bits (bnb-4bit); el adaptador se distribuye en safetensors |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | MIT (adaptador y código); modelo base Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el modelo base `unsloth/Qwen3-1.7B-unsloth-bnb-4bit` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen3-1.7B, un transformer decoder-only de 1,7 mil millones de parámetros. El ajuste se aplicó a las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, con rango r=8 y lora_alpha=16. El entrenamiento se realizó con QLoRA (base en 4 bits) en una RTX 4060 de 8 GB en precisión bf16, durante 3 épocas (177 pasos), con una duración total de 10 minutos y 32 segundos.

El conjunto de datos empleado es `pandakingpunc/turkce-distil-sohbet`, con 521 ejemplos (467 de entrenamiento y 54 de validación), compuesto por un 80 % de turco y un 20 % de inglés. Según la model card, los ejemplos provienen de salidas de modelos maestros (DeepSeek v4.1 Flash, MiMo v2.6 Pro y Kimi K3.1 Pro). La pérdida de evaluación descendió de 2,6733 en el modelo base a 1,5157 en la tercera época. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación posteriores al ajuste supervisado.

## Capacidades

- Generación de texto conversacional en turco e inglés, con una personalidad de asistente definida por el prompt de sistema del autor.
- Conversación multi-turno mediante plantilla de chat (chat template) de Qwen3.
- Modo de razonamiento desactivable mediante el parámetro `enable_thinking=False` en la plantilla de chat (etiquetas think del modelo base).
- Capacidades heredadas del modelo base Qwen3-1.7B (generación de texto, respuesta a instrucciones), aunque el ajuste se centró en estilo conversacional y no se documenta mejora en tareas de código o matemáticas.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Prototipado de asistentes conversacionales en turco: el adaptador permite experimentar con un chatbot de bajo coste en una GPU de consumo, útil para validar flujos de conversación antes de escalar a modelos mayores.
- Demostraciones educativas de QLoRA: sirve como ejemplo reproducible de ajuste fino con LoRA sobre un modelo de 1,7B en menos de 11 minutos y con 8 GB de VRAM.
- Aplicaciones de ocio y proyectos personales: el propio autor lo enmarca como un modelo de entretenimiento dentro de la aplicación "Panda Bilgeleşiyor", adecuado para demos lúdicas y no para tareas críticas.
- Investigación sobre adaptación de idioma de bajo presupuesto: permite estudiar cómo un conjunto de 521 ejemplos en turco modifica el comportamiento conversacional de un modelo base pequeño.
- Integración en aplicaciones web o de terminal de código abierto: el repositorio de GitHub del autor incluye una aplicación web y de terminal que consume este adaptador, lo que facilita su despliegue en entornos de demostración.
- Evaluación comparativa de técnicas PEFT: útil como referencia para comparar configuraciones de LoRA (rango, alpha, proyecciones objetivo) en modelos de menos de 2B parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica documentada es la pérdida de evaluación del ajuste: 2,6733 en el modelo base frente a 1,5157 en la tercera época.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB con el modelo base en 4 bits (bnb-4bit) y el adaptador LoRA cargado; el entrenamiento se realizó en una RTX 4060 de 8 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en 4 bits; RTX 4060 (8 GB) fue suficiente para el entrenamiento completo.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; también en GPUs integradas con suficiente memoria compartida, aunque con latencia mayor.
- Opciones de despliegue: el ejemplo oficial usa Unsloth (`FastLanguageModel.from_pretrained` con `load_in_4bit=True`); al ser un adaptador PEFT sobre Qwen3-1.7B, es compatible con la librería `peft` de Hugging Face y, previsiblemente, con vLLM o llama.cpp tras fusionar el adaptador con el modelo base (no documentado por el autor).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Panda Bilgeleşiyor — Mustilico 2.0 | 1,7B (base) + LoRA | No disponible (ejemplo con 2304) | MIT (adaptador) / Apache 2.0 (base) | Hugging Face (PEFT) | Experimental, conversacional en turco, entrenado con 521 ejemplos |
| Qwen3-1.7B | 1,7B | No disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo base oficial, multilingüe general |
| Adaptadores LoRA comunitarios sobre Qwen3-1.7B | 1,7B (base) + LoRA | Variable | Variable (según autor) | Hugging Face | Calidad y datos muy dispares; no hay comparativa publicada con este adaptador |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo es experimental y de entretenimiento, y desaconseja su uso en producción o en tareas serias.
- Riesgo elevado de alucinación y de respuestas absurdas, según la propia model card ("hata yapar, yer yer absürd saçmalar").
- Entrenado con solo 521 ejemplos, lo que limita la generalización y la cobertura de temas.
- Capacidades multilingües limitadas a turco e inglés; no se documenta soporte para otros idiomas.
- Posible sesgo heredado del modelo base Qwen3-1.7B y de los modelos maestros que generaron el conjunto de datos.
- La licencia MIT del adaptador no exime de revisar las condiciones de uso de los modelos maestros (DeepSeek v4.1 Flash, MiMo v2.6 Pro, Kimi K3.1 Pro) antes de un uso comercial, tal como señala el autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación por parte de la comunidad.
- No se documentan pruebas de seguridad, filtrado de contenido ni evaluación de sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pandakingpunc/panda-bilgelesiyor-mustilico-2.0
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base cuantizado (Unsloth): https://huggingface.co/unsloth/Qwen3-1.7B-unsloth-bnb-4bit
- Conjunto de datos: https://huggingface.co/datasets/pandakingpunc/turkce-distil-sohbet
- Repositorio GitHub (aplicación y scripts de entrenamiento): https://github.com/pandakingpunc/panda-bilgelesiyor
- Serie Megazeka (proyecto relacionado del autor): https://pandakingpunc.github.io/megazeka-site/
- Proyectos previos de la serie Panda: https://github.com/pandakingpunc/panda-doguyor, https://github.com/pandakingpunc/panda-ciziyor, https://github.com/pandakingpunc/panda-cekiyor
