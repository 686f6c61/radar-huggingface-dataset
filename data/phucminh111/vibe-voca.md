# PhucMinh111/vibe-voca

## Resumen

vibe-voca es un modelo de síntesis de voz (text-to-speech) de tamano reducido, aproximadamente 5 millones de parámetros y salida a 24 kHz, especializado en vietnamita e inglés. Lo desarrolla el usuario PhucMinh111 y se distribuye como un ajuste fino (fine-tuning) del modelo base `n4ze3m/tiny-voca`. Resuelve el problema de disponer de un TTS ligero, con voces vietnamitas específicas y calidad medible en términos de tasa de error de caracteres y palabras, algo poco habitual en modelos de este tamano.

El modelo se publica con un peso de inferencia (`vibe-voca.pt`) exportado de la ejecución de entrenamiento v2f en el paso 32000, y se acompana de un paquete Python instalable desde GitHub (`vibe-voca`) con utilidades de inferencia y síntesis. Incluye varias voces: `vi_female` (entrenada con 25 h de InfoRe), `vi_adam` (50 h sintéticas de Adam-TTS), `vi_nguoi_phu_nu` (voz clonada de uso privado) y las voces inglesas `F2` y `M2` heredadas del modelo base.

Es relevante ahora porque demuestra que un TTS de ~5M de parámetros puede alcanzar un CER del 1,05 % en vietnamita con datos reales, lo que lo hace viable para despliegues en dispositivos con recursos limitados. No obstante, su licencia derivada y el uso de datos con términos no verificados imponen restricciones importantes para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS derivado de tiny-voca) |
| Parametros totales | ~5M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi), inglés (en) |
| Licencia | other (tiny-voca-derived) |
| Formato de pesos | `.pt` (PyTorch); export de inferencia `vibe-voca.pt` |
| Frecuencia de muestreo | 24 kHz |
| Tamano del repositorio | 0,1 GB |
| Modelo base | n4ze3m/tiny-voca (Apache-2.0) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la información disponible. El modelo se presenta como un ajuste fino del TTS `n4ze3m/tiny-voca`, con un total de aproximadamente 5 millones de parámetros y síntesis a 24 kHz. El artefacto publicado (`vibe-voca.pt`) corresponde al paso 32000 de la ejecución de entrenamiento v2f, exportado para inferencia.

En cuanto a los datos, la voz `vi_female` se entrenó con 25 horas del corpus InfoRe (CC-BY-4.0); la voz `vi_adam` con 50 horas sintéticas de Adam-TTS, cuyos términos no están verificados; y `vi_nguoi_phu_nu` es una voz clonada para uso privado. Las voces inglesas `F2` y `M2` se mantienen idénticas al modelo base. No se especifican el número total de tokens, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz en vietnamita e inglés a 24 kHz.
- Múltiples voces preentrenadas: `vi_female`, `vi_adam`, `vi_nguoi_phu_nu`, `F2` y `M2`.
- Control de textura mediante el parámetro `Settings(texture=...)` en la API de síntesis.
- API Python simple: `pretrained(device)` para cargar el modelo y `synthesize(model, texto, voz, settings)` para generar audio.
- Instalación vía pip desde el repositorio Git de GitHub.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni otras capacidades más allá de TTS.

## Casos de uso

- Lectura de contenidos en vietnamita: el modelo convierte artículos o documentación a audio con la voz `vi_female`, que presenta el CER más bajo (1,05 %), adecuado para audiolibros o accesibilidad.
- Asistentes de voz embebidos: con ~5M de parámetros y salida a 24 kHz, puede integrarse en dispositivos con poca memoria para respuestas habladas en vietnamita.
- Pruebas de concepto de TTS bilingüe: permite generar audio en vietnamita e inglés desde el mismo paquete, útil para prototipos de aplicaciones multilingües.
- Generación de avisos y notificaciones: síntesis de mensajes cortos en vietnamita para sistemas de megafonía o alertas automatizadas.
- Investigación en clonación de voz: la voz `vi_nguoi_phu_nu` sirve como ejemplo de clonación, aunque restringida a uso privado.
- Evaluación comparativa de TTS ligeros: sus métricas CER/WER publicadas permiten compararlo con otros modelos pequenos en tareas de síntesis vietnamita.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos con PhoWhisper sobre 80 frases de test:

| Voz | Datos | CER | WER |
|---|---|---|---|
| `vi_female` | InfoRe 25 h | 1,05 % | 2,47 % |
| `vi_adam` | Adam-TTS 50 h (sintético) | 3,09 % | 6,04 % |
| `vi_nguoi_phu_nu` | voz clonada (uso privado) | 4,50 % | 8,29 % |
| `F2`, `M2` | tiny-voca (inglés) | idéntico a tiny-voca | idéntico a tiny-voca |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a un modelo TTS.

## Requisitos de hardware

- VRAM estimada: muy baja, coherente con un modelo de ~5M de parámetros y un repositorio de 0,1 GB; no se proporciona una cifra exacta.
- GPU recomendadas: cualquier GPU con soporte CUDA; el código de ejemplo usa `pretrained("cuda")`.
- Cabe en GPU de consumo: sí, por el reducido tamano del modelo, aunque no se especifican modelos concretos.
- Opciones de despliegue: paquete Python `vibe-voca` instalado desde GitHub; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Contexto | Notas |
|---|---|---|---|---|---|
| vibe-voca | ~5M | vi, en | other (tiny-voca-derived) | no disponible | CER 1,05 % en vietnamita (voz `vi_female`) |
| tiny-voca (base) | ~5M (estimado) | en | Apache-2.0 | no disponible | Modelo base; voces F2/M2 idénticas |
| Otros TTS ligeros | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Licencia derivada de tiny-voca con nombre propio (`tiny-voca-derived`), lo que puede restringir el uso comercial; es necesario revisar los términos.
- Los datos de Adam-TTS son sintéticos y sus términos no están verificados, lo que introduce riesgo legal.
- La voz `vi_nguoi_phu_nu` es una clonación para uso privado; el repositorio debe mantenerse privado según el autor.
- Riesgo de alucinación y errores de pronunciación, reflejado en los CER/WER de las voces menos afinadas (hasta 8,29 % WER).
- Solo se documentan vietnamita e inglés; no hay soporte multilingüe adicional.
- No se especifican sesgos conocidos ni limitaciones de contexto.
- El modelo tiene 0 descargas y 0 likes, por lo que carece de validación comunitaria.
- No se detallan requisitos de hardware ni latencia, lo que dificulta planificar producción.

## Enlaces

- Hugging Face: https://huggingface.co/PhucMinh111/vibe-voca
- Modelo base: https://huggingface.co/n4ze3m/tiny-voca
- Código: https://github.com/miphucpham-ui/vibe-voca
