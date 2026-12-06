# Truthseeker87/solarhive-26b-a4b-nf4

## Resumen
SolarHive 26B A4B NF4 es la variante cuantizada a 4 bits (NF4) del modelo fusionado solarhive-26b-a4b-merged, desarrollado por el usuario Truthseeker87. Se trata de un ajuste fino mediante LoRA sobre Gemma 4 26B A4B, un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales (texto e imagen), especializado en inteligencia energética para comunidades solares: producción fotovoltaica, gestión de baterías, optimización de red y coordinación vecinal. El modelo incorpora function calling nativo y razonamiento con herramientas de forma selectiva.

La propuesta del autor es un prototipo de aprendizaje, no un producto validado: no controla equipos reales y la batería compartida es un simulador. Aun así, resulta relevante como ejemplo de especialización de un modelo base grande mediante LoRA sobre un dominio vertical concreto y de su empaquetado pre-cuantizado para despliegue en Hugging Face Spaces y Google Colab sin cuantización en tiempo de ejecución.

El modelo tiene 25.805.936.206 parámetros totales según los pesos reales en safetensors (la model card cita 25,2B totales y 3,8B activos por token), una ventana de contexto de 256K tokens, un codificador visual de aproximadamente 550M de parámetros y licencia MIT. El repositorio ocupa 96,8 GB y el archivo de pesos cuantizado ronda los 48,34 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal texto-imagen; base Gemma 4 26B A4B (8/128 expertos + 1 compartido) |
| Parametros totales | 25.805.936.206 (25,2B segun model card) |
| Parametros activos | 3,8B por token (MoE disperso) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | NF4 (4-bit NormalFloat) via bitsandbytes, con dtype de computo BF16; capas no cuantizadas (embeddings, layer norms, gates) en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (bitsandbytes NF4 serializado); libreria transformers |
| Codificador visual | ~550M de parametros |
| Capas cuantizadas | 426 de 861 capas con pesos (lineales) |
| Tamano en disco | 48,34 GB (pesos NF4, GB decimales); repo completo 96,8 GB |
| Modelo base | Truthseeker87/solarhive-26b-a4b-merged (BF16) |
| Dataset de ajuste | Truthseeker87/solarhive-community-solar-multimodal |

## Arquitectura y entrenamiento
El modelo parte de Gemma 4 26B A4B, un transformer de mezcla de expertos con 8 de 128 expertos activos mas un experto compartido por token, lo que resulta en 3,8B parametros activos sobre 25,2B totales. Incorpora un codificador visual de aproximadamente 550M de parametros que habilita la entrada de imagenes (pipeline image-text-to-text). La ventana de contexto es de 256K tokens. Segun la model card, el modelo base soporta function calling nativo y flujos agenticos.

El ajuste se realizo mediante LoRA sobre el modelo fusionado, con un dataset multimodal propio de dominio solar comunitario (Truthseeker87/solarhive-community-solar-multimodal). La perdida de entrenamiento reportada es de 0,6956 (media de los ultimos 20 pasos), sin validacion medida, por lo que el autor advierte que no sirve para comparar calidad entre variantes. Posteriormente, el modelo fusionado se cuantizo a NF4 con bitsandbytes (426 de 861 capas lineales), manteniendo embeddings, layer norms y gates en BF16, y se serializo el resultado para que cargue directamente en NF4 sin necesidad de un BitsAndBytesConfig explicito ni de cuantizacion en tiempo de ejecucion. No se documenta el volumen de tokens de entrenamiento ni la composicion detallada del dataset, ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto y razonamiento sobre dominio energetico: produccion solar, gestion de baterias, optimizacion de red y coordinacion de comunidades.
- Vision y VQA multimodal: analisis de cielo, inspeccion de paneles y evaluacion de tejados o barrios a partir de imagenes, heredado del codificador visual del modelo base. El autor no puntuo el rendimiento en VQA.
- Function calling nativo para cinco herramientas energeticas definidas en la model card.
- Razonamiento con herramientas selectivo: respuestas fundamentadas en datos de API en vivo, con riesgo de cifras incorrectas segun el propio autor.
- Soporte de conversaciones multi-turno con contexto largo (256K tokens).
- Capacidades agenticas y de razonamiento multi-paso heredadas del modelo base Gemma 4.
- Multilingue: limitado a ingles segun la model card.

## Casos de uso
- Asesor energetico para comunidades solares: el modelo puede responder consultas sobre planificacion de excedentes solares de mediodia, irradiancia y cobertura nubosa usando su contexto de 256K tokens y su especializacion de dominio.
- Analisis visual de instalaciones: a partir de fotografias de tejados o paneles, el modelo puede realizar evaluaciones preliminares de idoneidad o estado, apoyandose en el codificador visual de ~550M de parametros.
- Integracion con APIs meteorologicas y de red: mediante function calling nativo, el modelo puede invocar herramientas que consulten datos en vivo de irradiancia o previsiones y fundamentar la respuesta en ellos.
- Prototipado de asistentes conversacionales en Spaces o Colab: al cargarse directamente en NF4 sin cuantizacion en tiempo de ejecucion, reduce el tiempo de arranque y simplifica el despliegue en entornos con GPU unica.
- Simulacion de gestion de bateria compartida: el modelo puede razonar sobre escenarios de carga y descarga en una microrred comunitaria simulada, util para docencia o validacion de ideas.
- Educacion y divulgacion energetica: generacion de explicaciones sobre balance energetico, autoconsumo o coordinacion vecinal en ingles para materiales formativos.
- Investigacion sobre especializacion de dominio: sirve como referencia de como un LoRA sobre un MoE multimodal grande puede orientarse a un vertical concreto y empaquetarse cuantizado.

## Benchmarks y rendimiento
La model card incluye benchmarks publicados por Google para el modelo base Gemma 4, que sirven de contexto de seleccion y no miden la calidad de SolarHive. No se han publicado resultados de benchmarks propios del ajuste SolarHive en la informacion disponible.

| Benchmark | Uso previsto | E4B | 26B A4B (base) | 31B |
|---|---|---|---|---|
| MMMU Pro (vision) | VQA de cielo y paneles | 52,6% | 73,8% | 76,9% |
| MATH-Vision | Razonamiento visual sobre datos solares | 59,5% | 82,4% | 85,6% |
| OmniDocBench (menor es mejor) | Comprension de documentos | 0,181 | 0,149 | 0,131 |
| MMLU Pro | Experiencia de dominio (asesoria energetica) | 69,4% | 82,6% | 85,2% |
| GPQA Diamond | Razonamiento cientifico | 58,6% | 82,3% | 84,3% |
| MRCR v2 128K | Recuperacion en contexto largo | 25,4% | 44,1% | 66,4% |

El autor reporta ademas que, en la ejecucion de mayo de 2026, la variante NF4 obtuvo la misma puntuacion de enrutamiento de herramientas que la variante BF16 fusionada (4 de 5 prompts de herramienta), aunque advierte que una sola ejecucion no demuestra que la cuantizacion sea sin perdida. La perdida de entrenamiento fue de 0,6956 para 26B A4B y 0,9218 para E4B, sin validacion medida.

## Requisitos de hardware
- VRAM estimada: en la ejecucion de mayo de 2026 el modelo uso 49,2 GB de memoria de GPU en una sola GPU (cuaderno 3, celda 47). Los pesos NF4 ocupan 48,34 GB en disco.
- GPU recomendadas: se necesita una GPU con al menos ~50 GB de memoria, como A100 80GB, H100 80GB o L40S 48GB (ajustada). No cabe en GPUs de consumo como RTX 4090 (24 GB) ni RTX 3090 (24 GB) en configuracion completa.
- Opciones de despliegue: transformers con bitsandbytes (carga directa en NF4 sin BitsAndBytesConfig explicito), Hugging Face Spaces y Google Colab segun el autor. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros (total / activo) | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SolarHive 26B A4B NF4 | 25,2B / 3,8B | 256K | MoE multimodal, NF4 | MIT | Hugging Face |
| Gemma 4 26B A4B (base) | 25,2B / 3,8B | 256K | MoE multimodal, BF16 | Segun Google (no indicada) | Google / Hugging Face |
| SolarHive E4B | 8B / 4,5B efectivos | 128K | Dense + PLE multimodal | MIT (presumible, no confirmado) | Hugging Face (Truthseeker87/solarhive-e4b-ollama) |
| Gemma 4 31B | 30,7B / 30,7B | 256K | Dense multimodal | Segun Google (no indicada) | Google / Hugging Face |

Frente a la variante E4B, SolarHive 26B A4B ofrece mayor contexto (256K frente a 128K) y mejores puntuaciones del modelo base en vision y razonamiento, a costa de un requisito de VRAM mucho mayor. Frente al 31B denso, el 26B A4B activa solo 3,8B parametros por token, lo que reduce el coste de inferencia, aunque el 31B obtiene puntuaciones superiores en los benchmarks publicados por Google (por ejemplo, 66,4% frente a 44,1% en MRCR v2 128K).

## Limitaciones y advertencias
- Prototipo de aprendizaje: no controla equipos reales y la bateria compartida es un simulador; ninguna comunidad real lo ha probado.
- Riesgo de alucinacion numerica: el propio autor advierte que las respuestas fundamentadas en herramientas pueden contener cifras incorrectas.
- VQA no evaluado: no hay puntuacion propia de calidad en analisis visual de cielo o paneles, pese a heredar el codificador visual del base.
- Evaluacion de contexto largo no realizada: no se ha medido el rendimiento real con la ventana de 256K tokens.
- Sin validacion medida: la perdida de entrenamiento reportada no permite comparar calidad entre variantes.
- Idioma: solo ingles, lo que limita su uso en entornos en castellano.
- Cuantizacion: una sola ejecucion no demuestra que NF4 sea sin perdida; puede haber degradacion no medida.
- Requisito de hardware elevado: ~49 GB de VRAM impide su uso en GPUs de consumo.
- Licencia MIT: permite uso comercial, pero el modelo base Gemma 4 puede tener condiciones propias de Google que conviene verificar antes de produccion.
- No se documenta soporte en motores de inferencia de alto rendimiento (vLLM, TGI, llama.cpp), lo que limita el despliegue en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Truthseeker87/solarhive-26b-a4b-nf4
- Modelo base fusionado: https://huggingface.co/Truthseeker87/solarhive-26b-a4b-merged
- Variante edge E4B: https://huggingface.co/Truthseeker87/solarhive-e4b-ollama
- Dataset: https://huggingface.co/datasets/Truthseeker87/solarhive-community-solar-multimodal
- Model card de Gemma 4 (referencia de benchmarks): https://gemma.ai/models/gemma-4/model-card/
- Paper referenciado (arxiv:2504.18851): https://arxiv.org/abs/2504.18851
- Paper referenciado (arxiv:2512.14982): https://arxiv.org/abs/2512.14982
- Paper referenciado (arxiv:2211.17192): https://arxiv.org/abs/2211.17192
