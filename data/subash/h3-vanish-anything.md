# subash/H3-Vanish-Anything

## Resumen

H3 Vanish Anything es un adaptador LoRA desarrollado por el usuario subash sobre el modelo base MiniMax-H3, orientado a la eliminación de objetos, personas y elementos atmosféricos en vídeo mediante instrucciones en lenguaje natural. Su propuesta diferencial es la eliminación sin máscara: el usuario escribe una frase como "Remove the red smoke" y el modelo reconstruye el fondo en lugar de requerir una máscara dibujada a mano o un primer fotograma limpio, lo que reduce considerablemente el trabajo manual en flujos de limpieza de vídeo y VFX.

El adaptador se distribuye como un archivo de pesos safetensors de aproximadamente 0,7 GB y está pensado para ejecutarse en ComfyUI sobre la variante de referencia Ref2VA de MiniMax-H3, no sobre el modelo de texto a vídeo estándar. La licencia MiniMax H3 Community License restringe expresamente el uso en la Unión Europea, el Reino Unido, Corea del Sur y Estados Unidos, y el repositorio está sujeto a acceso condicional (gated).

Su relevancia actual reside en que cubre una tarea clásica de postproducción (object removal, limpieza de plano, eliminación de atrezo o de elementos rodados) con un único prompt de texto, lo que abre la puerta a pipelines automatizados de limpieza de material rodado sin intervención artística por fotograma.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre MiniMax-H3; la arquitectura del modelo base no está detallada en la información disponible |
| Parámetros totales | No disponible (el adaptador ocupa 0,7 GB en disco; parámetros del base no disponibles) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (longitud de vídeo: se recomiendan 39 o 73 fotogramas; H3 exige 17·n + 5 fotogramas) |
| Tipos de cuantización | No disponible para el adaptador; el workflow de ComfyUI usa el base en BF16 prunado, un encoder Qwen3-VL 32B en NVFP4 AWQ y el VAE de vídeo en FP16 |
| Idiomas soportados | Inglés (en) |
| Licencia | MiniMax H3 Community License (licencia "other", con restricciones territoriales) |
| Formato de pesos | safetensors (`h3_vanish_anything.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un LoRA que se aplica sobre MiniMax-H3 en su variante de referencia (Ref2VA). Según la documentación, el adaptador no funciona con el modelo de texto a vídeo estándar, por lo que la tarea de vídeo a vídeo con referencia es un requisito de uso. El workflow de ComfyUI especifica una pila de tres componentes del base: `minimax_h3_ref2va_pruned_bf16.safetensors`, el encoder `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` y el VAE `minimax_h3_video_vae_fp16.safetensors`. Esto indica un pipeline con un LLM multimodal (Qwen3-VL de 32B) como codificador de la instrucción textual y un VAE de vídeo en FP16.

No se ha publicado información sobre el número de pasos de entrenamiento, la composición del dataset, el volumen de tokens o si se empleó RLHF o DPO. Los parámetros de inferencia recomendados son un rango de fuerza (strength) de 1,6 a 2,0, entre 12 y 25 pasos de difusión, resoluciones de 672x384 a 1024x576 (con 1344x736 reportado como válido en un plano con mucho detalle) y clips de 39 o 73 fotogramas. No se indica si el adaptador fue entrenado con datos de eliminación de objetos conmáscara sintética, aunque la ausencia de máscara en la inferencia sugiere un entrenamiento orientado a la instrucción directa.

## Capacidades

- Eliminación de objetos en vídeo mediante una frase en inglés ("Remove the ..."), sin dibujar máscara ni limpiar un primer fotograma.
- Eliminación de personas y animales: se documentan ejemplos con un hombre con paraguas morado, un perro con correa y un skater.
- Eliminación de atrezo y elementos finos: cables, cuerdas, redes.
- Eliminación de elementos atmosféricos y partículas: humo (incluido humo rojo), polvo, chispas de soldadura, nieve, burbujas, confeti.
- Reconstrucción del fondo tras eliminar el elemento: el modelo genera contenido plausible en la zona ocluida.
- Acepta instrucciones con múltiples elementos: "Remove the ropes and the net", "Remove the car and the dust", "Remove the cigarette and the smoke".
- Integración en ComfyUI mediante workflow JSON y el nodo de la librería `minimax-h3`.
- Control de intensidad por parámetro de fuerza (1,6 por defecto; 2,0 para humo denso, polvo o nieve, o cuando el elemento persiste).

No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni tool calling: es un adaptador de vídeo a vídeo, no un modelo conversacional.

## Casos de uso

- Limpieza de atrezo en rodaje: eliminar cables, cuerdas o equipos de seguridad que entraron en plano. Basta con escribir "Remove the cable and the ropes" con fuerza 1,6; el modelo reconstruye la zona sin máscara, lo que ahorra el rotoscopiado manual fotograma a fotograma.
- Eliminación de personas y transeúntes en tomas de exteriores: por ejemplo, quitar a un peatón con paraguas de un plano rodado en calle. El caso "Remove the man with the purple umbrella" está documentado como ejemplo real y funciona con fuerza 1,6.
- VFX de bajo presupuesto y publicidad: eliminar chispas de soldadura, confeti o polvo de ambiente en anuncios, sin necesidad de una pasada de cómputo tradicional con tracking y plate limpio.
- Limpieza de tomas submarinas con burbujas o tomas en condiciones de nieve y lluvia: los ejemplos con burbujas y nieve demuestran que el modelo puede retirar partículas dispersas en toda la imagen, algo costoso de hacer con inpainting basado en máscaras.
- Postproducción de vídeo documental o corporativo: eliminar objetos ajenos al relato (coches, humo de una calle, un skater de fondo) de material no controlado, mientras el operador ajusta fuerza y longitud del clip.
- Pre-pasada en composición: usar el resultado como base en la zona donde estaba el objeto y conservar el original fuera de esa región, para luego integrar con una comp del plano original. El propio autor recomienda este uso para no comprometer el resto del fotograma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La documentación únicamente describe ejemplos cualitativos con clips reales no vistos durante el entrenamiento y una combinación de parámetros recomendada (strength 1,6–2,0, 12–25 pasos, 672x384–1024x576, 39 o 73 fotogramas).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el autor indica que se ha probado en "96 GB" y que "las tarjetas más pequeñas no se han probado". Por la pila de componentes (encoder Qwen3-VL de 32B en NVFP4 AWQ, base prunado en BF16, VAE en FP16) se requiere previsiblemente un equipo de gama alta.
- GPU recomendadas: ninguna indicada en la información disponible; tan solo se cita una configuración de 96 GB como entorno de pruebas.
- Cabeza en GPU de consumo: no hay datos que lo confirmen; no se ha probado en tarjetas más pequeñas.
- Opciones de despliegue: ComfyUI con los nodos de la librería `minimax-h3` y los nodos de VideoHelperSuite para el último paso; el workflow JSON `H3_Vanish_Anything_workflow.json` se incluye en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Los pasos de muestreo recomendados son 12 para pruebas y 25 para el resultado final, lo que da una idea relativa del coste computacional.

## Comparativa con modelos similares

No se dispone de información sobre alternativas comparables (por ejemplo, otros modelos de eliminación de objetos en vídeo o de inpainting de vídeo con prompts) en el material proporcionado. Se indica, no obstante, la comparación interna relevante: este LoRA solo es funcional sobre la variante de referencia Ref2VA de MiniMax-H3, y no sobre la versión de texto a vídeo estándar.

| Modelo | Tipo | Base | Licencia | Restricciones territoriales | Notas |
|---|---|---|---|---|---|
| H3 Vanish Anything | LoRA vídeo a vídeo | MiniMax-H3 (Ref2VA) | MiniMax H3 Community License | Excluye UE, Reino Unido, Corea del Sur y EE. UU. | Eliminación sin máscara por prompt de texto |
| MiniMax-H3 (Ref2VA) | Modelo base | — | MiniMax H3 Community License | Excluye UE, Reino Unido, Corea del Sur y EE. UU. | Necesario para ejecutar el LoRA |
| Otras alternativas | No disponible | No disponible | No disponible | No disponible | No se han identificado en la información disponible |

## Limitaciones y advertencias

- La licencia MiniMax H3 Community License excluye expresamente la Unión Europea, el Reino Unido, Corea del Sur y Estados Unidos; el acceso al repositorio está condicionado (gated) y exige aceptar el acuerdo y declarar el país.
- El LoRA solo funciona con la variante de referencia (Ref2VA) de MiniMax-H3; con el modelo de texto a vídeo estándar no es operativo.
- El fondo reconstruido es generado, no es el fondo real: encaja en el plano, pero no corresponde al material original.
- Por encima de 1024x576 aparecen patrones de puntos finos en algunos clips, sobre todo en imágenes suaves con poco contraste; se recomienda volver a 1024x576.
- Con fuerza 2,0 el modelo puede eliminar más de lo solicitado; se recomienda empezar con 1,6.
- Los textos pequeños (rótulos, matrículas) pueden alterarse.
- Los objetos finos en clips largos pueden permanecer; los clips más cortos ayudan.
- El repositorio registra 0 descargas y 0 likes, con creación y última actualización el 2026-12-27: es un adaptador recién publicado y sin validación comunitaria ni resultados de benchmarks.
- En composiciones se recomienda aplicar el resultado solo en la zona donde estaba el objeto y conservar el original en el resto del fotograma.
- No hay datos sobre sesgos, tasa de alucinación en reconstrucción de fondo ni evaluación cuantitativa; el único idioma de instrucción documentado es el inglés.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/subash/H3-Vanish-Anything
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia MiniMax H3 Community License: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Vídeo de demostración: https://huggingface.co/subash/H3-Vanish-Anything/resolve/main/H3_Vanish_Anything_video.mp4
- Workflow de ComfyUI: `H3_Vanish_Anything_workflow.json` (incluido en el repositorio)
- Pesos del LoRA: `h3_vanish_anything.safetensors` (incluido en el repositorio)
