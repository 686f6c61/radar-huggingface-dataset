# RohanNaga/doomdit-nexttic

## Resumen

Doomdit-nexttic es el conjunto de checkpoints publicado por RohanNaga (Nagabhirava, Chirumamilla y Liu) para el trabajo "DoomShift: How Much Adaptation Do World Models Need Under Domain Shift?", presentado en los workshops de CoRL 2026 (PhysWM, TAG, EEAI y G4DWM-AD). Se trata de tres modelos de difusion de imagen preentrenados (SD 1.4 U-Net, PixArt-alpha y SD 3.5 Medium) convertidos en modelos del mundo "next-tic" para Doom: predicen el latente del siguiente fotograma a partir de 32 latentes de contexto y de los 19 botones que el motor ejecuto en cada uno de esos tics.

El interes del repositorio no es un modelo generativo generalista, sino un banco de pruebas controlado para medir cuanto hay que adaptar un world model cuando cambia el dominio: los modelos se entrenan en 4 mapas de Doom y se evaluan en 13 mapas nunca vistos. El repositorio incluye ademas los decodificadores VAE afinados con los que se decodifican las metricas publicadas y todas las ejecuciones de adaptacion (LoRA de rango 16 y fine-tuning completo) sobre esos 13 mapas.

El tamano del repositorio es de 334,1 GB, con snapshots de hasta 9,5 GB por checkpoint en el caso de SD 3.5 Medium. No es un modelo para inferencia conversacional ni para produccion de texto: es material de investigacion en control basado en modelos y generacion de video condicionada por acciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbones de difusion de imagen (U-Net en SD 1.4, transformer de difusion en PixArt-alpha y SD 3.5 Medium) adaptados a prediccion de latente next-tic condicionada por accion |
| Parametros totales | 860 M (SD 1.4 U-Net), 628 M (PixArt-alpha), 2,27 B (SD 3.5 Medium) |
| Parametros activos | no disponible (no son modelos MoE) |
| Longitud de contexto | 32 tics de contexto (latentes) mas los 19 botones ejecutados en cada tic |
| Tipos de cuantizacion | no disponible; los snapshots se distribuyen en fp32 (EMA) y bf16 |
| Idiomas soportados | no disponible (modelo de imagen, no de lenguaje) |
| Licencia | other / per-backbone (licencia heredada del backbone correspondiente; ver seccion Licensing del repositorio) |
| Formato de pesos | `.pt` (snapshots PyTorch con pesos vivos y EMA), adaptadores LoRA en `.pt`; tags de libreria: diffusers, safetensors |

## Arquitectura y entrenamiento

Los tres backbones comparten una misma receta de entrenamiento: prediccion de v (v-prediction) con aumento de ruido en el contexto, 200 000 actualizaciones con batch global de 32, tasa de aprendizaje de 5e-5 con 2 000 pasos de warmup, autocast en bf16 con AdamW fusionado y EMA mantenido en fp32 con decaimiento 0,9999. La condicion de accion se inyecta mediante una embedding de accion, una proyeccion de entrada y una embedding de ruido; el parametro `num_actions` queda sin uso cuando se activa `action_history`.

El protocolo de evaluacion es estricto: 4 mapas de entrenamiento y 13 mapas no vistos, prediccion a un tic de distancia, con la puntuacion calculada sobre la escena (HUD excluido) frente al fotograma original. El muestreo es DDIM de 10 pasos con v-prediction. Los decodificadores VAE incluidos se afinaron sobre fotogramas de los mapas de entrenamiento con MSE + 0,1 LPIPS y codificador congelado; se incluye tambien una variante solo MSE (receta del decodificador de GameNGen) para comparacion.

La parte de adaptacion es el nucleo del estudio: adaptadores LoRA de rango 16 entrenados sobre 8 episodios del mapa nuevo durante 4 000 actualizaciones (el 2 % de las actualizaciones de preentrenamiento, aproximadamente el 1 % del computo). Los adaptadores guardan solo los pesos LoRA y las pocas partes entrenadas en completo (embedding de accion, proyeccion de entrada, embedding de ruido) y referencian el snapshot congelado de origen, que se descarga por separado. Cada ejecucion registra en `scores.jsonl` PSNR de escena, LPIPS, decodificador usado y los sha256 del snapshot y del split.

## Capacidades

- Prediccion del siguiente fotograma (latente) de Doom a partir de 32 latentes de contexto y del historial de acciones del motor.
- Condicionamiento por accion: 19 botones por tic, con una metrica especifica de "turn-response" que invierte la ultima accion de giro y comprueba si el desplazamiento horizontal predicho cambia de direccion.
- Generacion de imagen condicionada a accion en espacio latente con decodificacion VAE afinada.
- Adaptacion rapida a dominios nuevos (mapas no vistos) mediante LoRA de rango 16 o fine-tuning completo.
- Evaluacion reproducible con `eval_tf.py`, incluyendo pesos EMA y reconstruccion automatica del snapshot congelado que referencia cada adaptador.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidades de agente ni soporte multilingue: es un modelo del mundo visual, no un modelo de lenguaje.

## Casos de uso

- Investigacion en world models para videojuegos: reproducir el protocolo del paper (entrenar en 4 mapas, evaluar en 13 no vistos) para medir generalizacion y coste de adaptacion de distintos backbones de difusion bajo el mismo recipe.
- Estudio de domain shift controlado: usar los 13 mapas no vistos como banco de pruebas para cuantificar la caida de PSNR y LPIPS y cuanto se recupera con 4 000 actualizaciones de LoRA.
- Comparacion de estrategias de adaptacion: contrastar LoRA de rango 16 frente a fine-tuning completo del U-Net, que recupera mas (88 % frente a 72 % del aumento de LPIPS) pero entrena 205 veces mas parametros y olvida 2,7 veces mas en los mapas de entrenamiento (1,08 frente a 0,40 dB).
- Simulacion de entorno para agentes de refuerzo: generar fotogramas plausibles condicionados por acciones para entrenar o aumentar politicas en un simulador de bajo coste antes de transferirlas al motor real.
- Evaluacion de decodificadores VAE: comparar la receta MSE + 0,1 LPIPS con la receta solo MSE de GameNGen sobre fotogramas de Doom, usando los decodificadores incluidos en el repositorio.
- Reproducibilidad de resultados academicos: los checkpoints a 0, 250, 500, 1k, 2k y 4k actualizaciones, junto con `log.jsonl`, `scores.jsonl` y los sha256, permiten auditar cada fila de la tabla de resultados del paper.
- Base para experimentos de transferencia entre backbones: el mismo recipe aplicado a U-Net (860 M), PixArt-alpha (628 M) y SD 3.5 Medium (2,27 B) permite aislar el efecto del backbone en la calidad de la prediccion a un tic.

## Benchmarks y rendimiento

Medianas sobre mapas, prediccion a un tic, puntuadas sobre la escena (HUD excluido) frente al fotograma original:

| Backbone | Scene PSNR (dB) ↑ train → unseen | LPIPS ↓ train → unseen | Turn-response ↑ train → unseen |
|---|---|---|---|
| SD 1.4 U-Net | 25,20 → 22,30 | 0,158 → 0,303 | 0,86 → 0,81 |
| PixArt-alpha | 25,18 → 22,38 | 0,159 → 0,285 | 0,84 → 0,79 |
| SD 3.5 Medium | 25,38 → 22,09 | 0,126 → 0,262 | 0,84 → 0,81 |

Resultados de adaptacion reportados en la model card: los adaptadores LoRA de rango 16 entrenados sobre 8 episodios del mapa nuevo durante 4 000 actualizaciones recuperan entre el 72 % y el 76 % del aumento de LPIPS y aproximadamente la mitad del PSNR perdido. El fine-tuning completo del U-Net recupera mas (88 % frente a 72 %) pero entrena 205 veces mas parametros y olvida 2,7 veces mas en los mapas de entrenamiento (1,08 frente a 0,40 dB).

Sobre la metrica turn-response: un modelo que ignora las acciones puntua 0 y un modelo perfecto puntuaria 0,89, porque el 11 % de los giros registrados mueven la vista demasiado poco para medirse en un solo tic.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia de los pesos, los snapshots van de 2,5 GB (PixArt-alpha) a 3,4 GB (U-Net SD 1.4) y 9,5 GB (SD 3.5 Medium), en fp32/bf16 segun el caso.
- GPU recomendadas: no disponible. Por tamano de pesos, SD 3.5 Medium (2,27 B) y los snapshots de 9,5 GB exigen GPUs de datacenter o de gama alta con suficiente VRAM; U-Net y PixArt-alpha son mas ligeros.
- Cabe en GPU consumer: no disponible como dato confirmado; el U-Net de 860 M y PixArt-alpha de 628 M son candidatos razonables en GPUs consumer de gama alta, pero la model card no da cifras de VRAM.
- Opciones de despliegue: el flujo oficial es el repositorio de codigo (clonar, instalar `requirements.txt`, descargar con `hf download`) y evaluar con `eval_tf.py`. El muestreo es DDIM de 10 pasos con v-prediction. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Doomdit-nexttic (SD 1.4 U-Net) | 860 M | 32 tics + 19 botones | PSNR 25,20 → 22,30; LPIPS 0,158 → 0,303 | per-backbone | Hugging Face, 334,1 GB de repo |
| Doomdit-nexttic (PixArt-alpha) | 628 M | 32 tics + 19 botones | PSNR 25,18 → 22,38; LPIPS 0,159 → 0,285 | per-backbone | Hugging Face |
| Doomdit-nexttic (SD 3.5 Medium) | 2,27 B | 32 tics + 19 botones | PSNR 25,38 → 22,09; LPIPS 0,126 → 0,262 | per-backbone | Hugging Face |
| GameNGen (referencia citada) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa externa con modelos de la misma categoria (world models de videojuegos condicionados por accion) no esta disponible en la informacion proporcionada; la model card solo menciona GameNGen como origen de la receta del decodificador MSE-only, sin cifras comparativas.

## Limitaciones y advertencias

- El modelo predice un solo tic hacia delante; no hay evidencia en la informacion disponible de rollouts largos estables.
- La caida de rendimiento al pasar a mapas no vistos es sustancial: entre 2,9 y 3,3 dB de PSNR y un aumento de LPIPS de 0,136 a 0,145 segun el backbone.
- La metrica turn-response tiene un techo de 0,89 por limitaciones de la propia medicion (el 11 % de los giros no son medibles en un tic).
- La licencia es "other" con esquema per-backbone: las condiciones de uso comercial dependen del backbone subyacente (SD 1.4, PixArt-alpha, SD 3.5 Medium) y deben consultarse en la seccion Licensing del repositorio antes de cualquier uso en produccion.
- El repositorio pesa 334,1 GB e incluye snapshots intermedios y ejecuciones preliminares; descargar solo los ficheros necesarios con `hf download --include`.
- Los adaptadores LoRA no son autocontenidos: referencian un snapshot congelado que hay que descargar por separado y verifican su sha256.
- Es material de investigacion (workshops de CoRL 2026) con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion visual: no cuantificado en la informacion disponible; la evaluacion se limita a PSNR, LPIPS y turn-response.

## Enlaces

- Hugging Face: https://huggingface.co/RohanNaga/doomdit-nexttic
- Pagina del proyecto: https://intelligent-control-lab.github.io/DoomShift/
- arXiv: https://arxiv.org/abs/2612.04225
- Paper (PDF): https://intelligent-control-lab.github.io/DoomShift/static/DoomShift.pdf
- Codigo: https://github.com/intelligent-control-lab/DoomShift
- Dataset de fotogramas: https://huggingface.co/datasets/RohanNaga/doom-dense-arnold
- Dataset de latentes: https://huggingface.co/datasets/RohanNaga/doom-dense-arnold-latents
- Licencia: https://huggingface.co/RohanNaga/doomdit-nexttic#licensing
