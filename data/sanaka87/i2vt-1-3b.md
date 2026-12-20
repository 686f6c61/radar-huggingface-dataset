# sanaka87/i2vt-1.3b

## Resumen

I2VT-1.3B es un adaptador LoRA para edicion de video guiada por texto, desarrollado por el usuario sanaka87 y construido sobre el modelo base ByteDance/Bernini-R-1.3B-Diffusers. Su proposito es ampliar las capacidades de un editor de video preentrenado hacia tareas nuevas (cambio de accion, cambio de expresion facial, movimiento corporal y reiluminacion de escena) sin necesidad de videos emparejados adicionales: el metodo I2VT (Image-to-Video Transfer) aprovecha un editor de imagenes congelado que guia la prediccion del editor de video en cada paso de su trayectoria de denoising.

El modelo resuelve un cuello de botella clasico de la edicion de video: la escasez de pares video-origen/video-destino etiquetados. Con solo imagenes, I2VT transfiere las capacidades de edicion a nivel de clip. El resultado es un LoRA de rango 128 que mejora las ediciones basicas del benchmark OpenVE-Bench y anade cuatro tareas nuevas evaluadas en OpenVE++.

Es relevante ahora porque demuestra que se puede expandir un editor de video con datos unicamente de imagen, sin cambios de arquitectura, y publica tanto los pesos LoRA como el dataset (I2VT-17K) y el benchmark (OpenVEPP-Bench) bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer DiT (Bernini-R-1.3B); el metodo I2VT usa un editor de imagenes congelado (JoyAI-Image-Edit) como guia |
| Parametros totales | No disponible (el modelo base es de 1.3B; el adaptador LoRA es de rango 128) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (pesos LoRA); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`bernini_lora_step_200.safetensors`, bf16) |

## Arquitectura y entrenamiento

I2VT-1.3B no es un modelo completo, sino un adaptador LoRA (rango 128, alpha 64) aplicado a todas las capas lineales del transformer DiT de Bernini-R-1.3B, con el backbone congelado. El metodo I2VT entrena al editor de video tratando cada imagen fuente como un video de un fotograma, mientras un editor de imagenes congelado (JoyAI-Image-Edit) guia su prediccion en cada paso de su propia trayectoria de denoising. No requiere videos emparejados nuevos ni cambios de arquitectura.

El entrenamiento se realizo sobre el dataset I2VT-17K con tasa de aprendizaje 2e-5, batch de 48 imagenes fuente, 200 pasos y 10 pasos de rollout por imagen. La escala de guia del editor de imagenes es 2 para acciones y movimientos corporales, y 1 para el pool de OpenVE, expresiones y reiluminacion. Toda la configuracion esta en `train_config.yaml`.

## Capacidades

- Edicion de video guiada por instrucciones de texto (pipeline video-to-video).
- Edicion de movimiento humano: cambio de giro de cabeza, redireccion de mirada y modificacion de acciones de cuerpo completo.
- Edicion de expresiones faciales.
- Reiluminacion de escena: la instruccion de texto especifica la fuente y direccion de luz.
- Ediciones basicas de OpenVE-Bench: estilo global, cambio local, cambio de fondo, eliminacion local y adicion local.
- Transferencia de capacidades desde un editor de imagenes congelado sin datos de video emparejados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues.

## Casos de uso

- Edicion de video de produccion audiovisual: cambiar la direccion de la luz en una escena rodada sin repetir el rodaje, usando una instruccion de texto que especifique fuente y direccion.
- Correccion de actuacion en postproduccion: modificar el giro de cabeza o la mirada de un actor en un clip existente sin regrabar, gracias a la edicion de movimiento humano.
- Ajuste de expresiones faciales en contenido de marketing: cambiar la expresion de un sujeto en un video promocional para adaptarlo a distintos tonos de campana.
- Generacion de variantes de accion para videojuegos o animacion: producir varias versiones de una accion corporal a partir de un clip base y mantener la consistencia con la fuente.
- Prototipado rapido de efectos visuales: reiluminar escenas de archivo para probar distintos esquemas de iluminacion antes de un rodaje real.
- Investigacion en edicion de video: usar el LoRA y el benchmark OpenVEPP-Bench como linea base reproducible para evaluar metodos de edicion instruccional sin videos emparejados.
- Limpieza y retoque de fondos en video: aplicar ediciones locales (eliminar o anadir elementos) sobre clips existentes con instrucciones de texto.

## Benchmarks y rendimiento

Los resultados se evaluan con jueces automaticos (Gemini 2.5 Pro y Gemini 3.8 Flash) que puntuan de 1 a 5 la adherencia a la instruccion, la consistencia con la fuente y la calidad visual; la puntuacion del clip es la media de las tres.

**OpenVE-Bench (ediciones basicas, juez Gemini 2.5 Pro):**

| Modelo | Global Style | Local Change | Background Change | Local Remove | Local Add | Overall |
|---|---|---|---|---|---|---|
| Bernini-R-1.3B | 3.27 | 4.01 | 2.94 | 2.88 | 2.41 | 3.10 |
| I2VT-1.3B | 3.93 | 4.01 | 3.12 | 3.45 | 2.59 | 3.42 |

**OpenVE++ (tareas nuevas):**

| Modelo | Juez | Action Change | Expression Change | Body Movement | Scene Relighting | Overall |
|---|---|---|---|---|---|---|
| Bernini-R-1.3B | Gemini 3.8 Flash | 1.43 | 1.50 | 1.10 | 2.11 | 1.54 |
| I2VT-1.3B | Gemini 3.8 Flash | 3.35 | 3.67 | 2.90 | 3.65 | 3.39 |
| Bernini-R-1.3B | Gemini 2.5 Pro | 1.83 | 2.00 | 1.14 | 2.43 | 1.85 |
| I2VT-1.3B | Gemini 2.5 Pro | 3.47 | 3.47 | 2.32 | 3.21 | 3.12 |

Las puntuaciones usan los ajustes oficiales de Bernini-R video-to-video: muestreador UniPC, 40 pasos, 81 fotogramas, guia APG (video fuente 1.25, imagen 4.5, texto 4.0), time shift 5 y semilla 42. No se emplea mejora de prompt.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 1.3B y los pesos LoRA ocupan 0.4 GB en bf16, por lo que la inferencia requiere cargar el modelo base completo ademas del adaptador.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no disponible; el modelo base de 1.3B en bf16 es compatible con GPUs de gama alta consumer, pero no se documentan requisitos concretos.
- Opciones de despliegue: libreria diffusers (pipeline video-to-video); los scripts de inferencia estan en el repositorio de codigo del proyecto. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de video).
- Latencia y throughput: no disponible; la configuracion de referencia usa 40 pasos de muestreo y 81 fotogramas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OpenVE-Bench Overall | OpenVE++ Overall (Gemini 2.5 Pro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| I2VT-1.3B | LoRA sobre 1.3B | No disponible | 3.42 | 3.12 | Apache 2.0 | Hugging Face (LoRA) |
| Bernini-R-1.3B | 1.3B | No disponible | 3.10 | 1.85 | Apache 2.0 | Hugging Face (modelo base) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos pueden modificar acciones y expresiones de personas reales en videos; el autor advierte explicitamente contra crear contenido enganoso sobre personas reales o sin su consentimiento, y pide etiquetar los videos editados como editados.
- Riesgo de alucinacion y artefactos visuales: no se documentan tasas de fallo ni evaluaciones de fidelidad fuera de los benchmarks citados.
- Limitaciones de contexto e idioma: no disponibles; no se especifican idiomas soportados ni longitud de contexto.
- Es un adaptador LoRA, no un modelo autonomo: requiere cargar el modelo base ByteDance/Bernini-R-1.3B-Diffusers y aplicar el LoRA en su transformer.
- Las puntuaciones de benchmark dependen de jueces automaticos (Gemini 2.5 Pro y Gemini 3.8 Flash) y de ajustes de muestreo concretos; la reproducibilidad fuera de esa configuracion no esta garantizada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso responsable queda condicionado por la advertencia sobre contenido de personas reales.

## Enlaces

- Hugging Face: https://huggingface.co/sanaka87/i2vt-1.3b
- Modelo base: https://huggingface.co/ByteDance/Bernini-R-1.3B-Diffusers
- Pagina del proyecto: https://i2v-transfer.github.io/
- Codigo: https://github.com/HorizonWind2004/i2v-transfer
- Dataset I2VT-17K: https://huggingface.co/datasets/sanaka87/I2VT-17K
- Benchmark OpenVEPP-Bench: https://huggingface.co/datasets/sanaka87/OpenVEPP-Bench
- Paper: https://arxiv.org/abs/2611.34941
