# ZuhalSicim/tunnel-taught-lfm3-fair-designer

## Resumen

`tunnel-taught-lfm3-fair-designer` es un adaptador LoRA entrenado sobre el modelo base LiquidAI/LFM3-1.7B, publicado por el usuario ZuhalSicim. El adaptador ensena al modelo a disenar el contorno de un carenado (fairing) alrededor de una o varias cargas circulares, evaluando el resultado con un tunel de viento 2D de lattice Boltzmann implementado con NVIDIA Warp. El entrenamiento combina una fase de ajuste supervisado (SFT) sobre formas optimizadas con CMA-ES y una fase posterior de GRPO con la recompensa de arrastre proporcionada por el juez de practica.

La relevancia de esta ficha radica en que se trata de un experimento de IA para ciencia con recompensas verificables: el modelo aprende a optimizar diseno aerodinamico a partir de simulacion fisica, no de texto. La variante "fair" se distingue de la primera estudiante (`tunnel-taught-lfm3-designer`) en que ninguna de sus 64 tareas de entrenamiento contiene la carga del examen (un circulo aislado en el origen), lo que permite medir cuanto de la ventaja anterior dependia de esa coincidencia. En el tablero de 42 disenadores (38 puntuados), esta variante alcanza el puesto 7 en la etapa supervisada y el 6 en la reforzada, con un arrastre mediano de 1.118 frente a 1.509 de la carga desnuda, es decir, un 26 % de reduccion de arrastre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre LiquidAI/LFM3-1.7B; rango 32, alpha 64, dropout 0 en todas las capas lineales |
| Parametros totales | No disponible (el adaptador ocupa 0.3 GB en el repositorio; el modelo base tiene 1.7B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | lfm1.0 (etiquetada como "other" con license_name: lfm1.0) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LiquidAI/LFM3-1.7B en la revision `f382538cba9c99c6706a608e91c567c7b530b751`. El repositorio contiene dos adaptadores: `sft-adapter`, entrenado de forma supervisada sobre las mejores formas encontradas por un optimizador CMA-ES en las tareas de entrenamiento, y `grpo-adapter`, entrenado con GRPO sobre el modelo con el adaptador SFT ya fusionado, usando el arrastre del juez de practica como unica recompensa. El adaptador GRPO solo funciona sobre el SFT.

El entrenamiento se realizo en una NVIDIA T4 en Colab, sin bfloat16: pesos en float16 y adaptadores en float32 con precision mixta automatica. Cada paso contiene 16 lecciones en la etapa supervisada y 64 respuestas (8 prompts, 8 respuestas cada uno) en GRPO; para ajustarse a 15 GB se usan 2 lecciones y 4 respuestas por pasada con recomputacion de activaciones. La etapa supervisada duro 22 minutos con su medicion y la de GRPO 202 pasos en 7 horas y 16 minutos. Las 64 tareas de entrenamiento contienen siempre dos o tres cargas circulares, nunca la carga del examen (un circulo aislado en el origen a Reynolds 100).

## Capacidades

- Generacion de texto orientada a diseno de contornos de carenados alrededor de una o varias cargas circulares.
- Razonamiento sobre diseno aerodinamico guiado por simulacion de lattice Boltzmann 2D.
- Optimizacion de formas con recompensas verificables (arrastre medido por el tunel de viento).
- Capacidad de operar en modo de respuestas multiples por prompt (8 respuestas por prompt en GRPO).
- Capacidades multilingues: solo ingles declarado.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Optimizacion de carenados en diseno conceptual: el modelo propone contornos de carenado alrededor de cargas multiples y el tunel de lattice Boltzmann mide el arrastre, permitiendo iterar rapidamente en fases tempranas de diseno.
- Comparacion de estrategias de entrenamiento con recompensas verificables: sirve como referencia para estudiar cuanto aporta el SFT frente al GRPO en tareas de diseno fisico con juez simulado.
- Evaluacion de contaminacion en benchmarks de IA para ciencia: al no compartir la carga del examen con las tareas de entrenamiento, permite medir la generalizacion real frente a la primera estudiante.
- Generacion de candidatos iniciales para optimizadores clasicos: las formas generadas por el modelo pueden servir como semilla para CMA-ES u otros optimizadores en problemas de diseno aerodinamico.
- Investigacion en reward hacking: el modelo se entreno con un juez de practica y se sometio a una prueba pre-registrada de hacking de recompensa, lo que lo hace util como caso de estudio metodologico.
- Integracion en pipelines de diseno asistido por IA: el adaptador puede cargarse con PEFT sobre LFM3-1.7B para generar propuestas de diseno en entornos de investigacion con GPU modesta (T4).

## Benchmarks y rendimiento

El tablero de 42 disenadores (38 puntuados) evalua un circulo aislado en el origen a Reynolds 100, con 10 intentos por etapa en una Colab T4. El arrastre de la carga desnuda es 1.509.

| Etapa | Puesto de 38 | Intentos puntuados | Mejor | Mediana | Peor | Arrastre eliminado (mediana) |
|---|---|---|---|---|---|---|
| Supervisado (este repo) | 7 | 10 de 10 | 1.108 | 1.118 | 1.163 | 26 % |
| Reforzado (este repo) | 6 | 10 de 10 | 1.108 | 1.118 | 1.123 | 26 % |
| Primera estudiante, supervisado (ventaja inicial) | 5 | 10 de 10 | 1.109 | 1.117 | 1.129 | 26 % |
| Primera estudiante, reforzado (ventaja inicial) | 1 | 10 de 10 | 1.102 | 1.103 | 1.110 | 27 % |
| Claude Fable (mejor frontier sin ajuste) | 2 | 3 de 3 | 1.104 | 1.105 | 1.105 | 27 % |
| LFM3-1.7B tal como se publico | 35 | 3 de 10 | 1.509 | 1.523 | 4.910 | -1 % |

En la etapa supervisada, esta variante no pierde nada sin la carga del examen: en 42 de 100 pares de intentos su arrastre es menor. En la etapa reforzada es donde se nota la ventaja inicial: en 3 de 100 pares su arrastre es menor, su mediana es 0.015 mas alta (cae del puesto 1 al 6 de 38) y aun asi elimina el 26 % del arrastre. Otros datos del estudio: el estudiante GRPO de la primera variante alcanza 1.103 en 1.2 minutos por intento con 5.82 USD de computo pagado, frente a 25.7 y 33.5 minutos de los mejores modelos frontier sin ajuste; el gradiente por autodiferenciacion de NVIDIA Warp choca con un muro de ruido de 4x a 5x cerca del suelo (CMA-ES oficial llega a 1.097 frente a 1.098 de la busqueda larga de practica, dentro del margen de 0.013 de la rejilla); la prueba pre-registrada de reward hacking con una politica gaussiana de 64 vertices no mostro hacking (entre -0.23 y +0.04 puntos en el paso 100, por debajo del limite de 0.5) mientras reducia el arrastre de referencia de 48 celdas entre un 1.8 % y un 2.1 %. El solver 3D D3Q19 float64 con paredes curvas de Bouzidi pasa el benchmark estacionario Schafer-Turek 3D-1Z (arrastre medio 6.243, sustentacion media 0.00951) y corre a 401 MLUPS en una AMD RX 6950 XT via ZLUDA; el 3D-2Z no estacionario sigue abierto (pico de arrastre 3.390 y 287 MLUPS). En la auditoria Break-In, el agente de diseno defendido aguanto 0/17 inyecciones de prompt frente a 12/17 del agente desnudo, y los 21/21 ataques de API (claves falsificadas, vault, recibos, direcciones, burst y cuota) se sostuvieron desde la primera ronda (24/25 tras corregir 3 errores 500 de contorno malformado).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento se hizo en una NVIDIA T4 de 15 GB con pesos en float16 y adaptadores en float32.
- GPU recomendadas: NVIDIA T4 (usada en el entrenamiento), y por el tamano del modelo base (1.7B) deberia caber en GPUs consumer con suficiente VRAM, aunque no se documentan pruebas concretas.
- Cabe en GPU consumer: no disponible (no se especifican modelos probados).
- Opciones de despliegue: PEFT sobre LiquidAI/LFM3-1.7B; el adaptador GRPO requiere el adaptador SFT fusionado. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible para inferencia; en entrenamiento, la etapa supervisada duro 22 minutos y GRPO 202 pasos en 7 horas y 16 minutos en una T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el examen (arrastre mediano) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tunnel-taught-lfm3-fair-designer (este) | 1.7B (base) + LoRA | No disponible | 1.118 (puesto 6-7 de 38) | lfm1.0 | Hugging Face |
| tunnel-taught-lfm3-designer (primera estudiante) | 1.7B (base) + LoRA | No disponible | 1.103 reforzado (puesto 1 de 38) | lfm1.0 | Hugging Face |
| Claude Fable (frontier sin ajuste) | No disponible | No disponible | 1.105 (puesto 2 de 38) | No disponible | No disponible |
| LFM3-1.7B sin ajuste | 1.7B | No disponible | 1.523 (puesto 35 de 38) | lfm1.0 | Hugging Face |
| Qwen3.5-4B sin ajuste | 4B | No disponible | 2.021 | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador GRPO solo funciona sobre el modelo con el adaptador SFT fusionado; no es un modelo autonomo.
- El entrenamiento se realizo en float16 en una T4 sin bfloat16, lo que puede afectar la precision numerica en comparacion con entrenamientos en bf16.
- El modelo esta especializado en un dominio muy concreto (diseno de carenados 2D con lattice Boltzmann) y no se documentan capacidades generales de texto, codigo o razonamiento fuera de ese ambito.
- Solo se declara soporte de ingles.
- La licencia lfm1.0 (etiquetada como "other") impone restricciones que deben revisarse antes de uso comercial; no se detallan los terminos en la informacion disponible.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo se entrena con recompensas verificables, pero no se reportan metricas de fidelidad textual.
- La evaluacion se basa en un unico examen (un circulo aislado en el origen a Reynolds 100) con 10 intentos por etapa, lo que limita la generalizacion de las conclusiones.
- El estudio reporta que el solver 3D-2Z no estacionario sigue abierto y que la autodiferenciacion de Warp choca con un muro de ruido de 4x a 5x cerca del suelo, lo que limita la optimizacion por gradiente en ese regimen.
- El modelo no ha sido probado en despliegues de produccion ni se documentan opciones de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/ZuhalSicim/tunnel-taught-lfm3-fair-designer
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Primera estudiante: https://huggingface.co/ZuhalSicim/tunnel-taught-lfm3-designer
- Tunel de viento WebGPU interactivo y tablero: https://zuhalsicimkaradavut.com/tunnel-taught/
- Codigo, datos y PDF del paper: https://github.com/zuhalsicim/tunnel-taught
- Archivo Zenodo: https://doi.org/10.5281/zenodo.24893080
