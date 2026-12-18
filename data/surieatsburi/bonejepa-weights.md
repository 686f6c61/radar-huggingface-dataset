# surieatsburi/BoneJEPA-weights

## Resumen

BoneJEPA es un prototipo de investigación que aplica arquitecturas de predicción conjunta de representaciones (JEPA) al análisis de radiografías de hueso. Desarrollado por Surya Sunkara (usuario `surieatsburi`), el modelo se entrena exclusivamente con 2.710 radiografías sanas sin etiquetas de fractura, sin cajas delimitadoras y sin máscaras, y utiliza la "sorpresa" en el espacio latente como señal para localizar anomalías no vistas durante el entrenamiento.

El sistema combina un codificador DINOv2 congelado con un predictor enmascarado de cuatro capas y un banco de parches sanos agrupados por k-means (k=8) según anatomía. Sobre esa base se añade un modelo de mundo causal con AdaLN que guía un escáner foveado activo ("Virtual Eye") capaz de descubrir fracturas con solo 8 vistazos y aproximadamente el 12 % de los píxeles de la imagen.

Su relevancia radica en que demuestra que un modelo entrenado en una única GPU de portátil de 4 GB (RTX 3050) puede superar a un ViT entrenado desde cero con el 100 % de las etiquetas en AUROC de imagen (0,7354 frente a 0,7084) y alcanzar un AUROC de píxel de 0,9050 en FracAtlas. Es, no obstante, un prototipo de investigación no apto para diagnóstico clínico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | JEPA sobre codificador DINOv2 congelado (capas L6+L9+L12, 448x448) + predictor enmascarado de 4 capas con Beta-NLL heterocedástico + modelo de mundo causal con AdaLN para sacadas |
| Parámetros totales | no disponible (pesos del predictor: 14,5 MB; modelo de mundo: 33,8 MB) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen 448x448 píxeles) |
| Tipos de cuantización | no disponible (checkpoints en punto flotante PyTorch `.pt`) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) y NumPy (`.npz` para el banco de parches sanos) |

## Arquitectura y entrenamiento

BoneJEPA se apoya en un codificador DINOv2 congelado del que extrae características de las capas 6, 9 y 12 a resolución 448x448. Sobre esas características opera un predictor enmascarado de cuatro capas con pérdida Beta-NLL heteroscedástica, que estima la distribución de los parches sanos y produce una puntuación de "sorpresa" latente cuando un parche se desvía de la norma aprendida. El banco de parches sanos (`healthy_bank_v2.npz`) se construye con k-means (k=8) agrupando por anatomía, junto con estadísticas de calibración.

El entrenamiento se realizó íntegramente con 2.710 radiografías sanas, sin etiquetas de fractura, cajas ni máscaras, en una única GPU RTX 3050 de 4 GB. El modelo de mundo de sacadas (`saccade_wm_best.pt`) es un `ARPredictor` causal con AdaLN entrenado sobre trayectorias de hueso sano, que permite simular un ojo foveado que decide dónde mirar a continuación. La innovación principal es el uso de la sorpresa latente como detector zero-shot de anomalías y como señal de guiado para la búsqueda activa.

## Capacidades

- Localización zero-shot de anomalías en radiografías de hueso mediante sorpresa en el espacio latente, sin etiquetas de fractura durante el entrenamiento.
- Localización a nivel de píxel con AUROC de 0,9050 (completo) y 0,8634 (primer plano) sobre polígonos COCO de FracAtlas.
- Aprendizaje few-shot con sonda congelada: 0,7561 AUROC en test oficial con solo el 5 % de las fracturas (29 casos).
- Adaptación rápida a nuevos dominios (MURA, NIH ChestX-ray14) añadiendo 200 radiografías sanas de destino en 15 segundos.
- Simulación de ojo virtual foveado ("Virtual Eye") con 8 vistazos y ~12 % de píxeles, con tasa de descubrimiento de fracturas del 63,5 %.
- Interfaz Gradio independiente con escáner de sorpresa y simulador de ojo virtual.
- No dispone de generación de texto, tool calling, capacidades de agente ni soporte multilingüe; es un modelo puramente visual.

## Casos de uso

- Triaje de radiografías en investigación: el modelo puede señalar regiones sospechosas mediante sorpresa latente en radiografías no etiquetadas, sirviendo como filtro previo para revisión humana en estudios de detección de fracturas.
- Anotación asistida y generación de candidatos: al localizar píxeles anómalos con AUROC de 0,9050, puede proponer regiones de interés para que un radiólogo o un etiquetador las confirme, reduciendo el coste de anotación.
- Adaptación a nuevos dominios hospitalarios: añadiendo 200 radiografías sanas del nuevo centro en 15 segundos, el modelo mejora su AUROC (por ejemplo, de 0,586 a 0,663 en MURA), lo que permite desplegarlo en entornos con distribuciones de imagen distintas sin reentrenamiento completo.
- Detección cross-organ: el mismo pipeline aplicado a NIH ChestX-ray14 (pulmones) mejora de 0,581 a 0,624 AUROC, útil para explorar la generalización del método a otras modalidades anatómicas.
- Búsqueda activa con ojo virtual: el modelo de mundo de sacadas puede guiar la adquisición de vistazos en sistemas de imagen con campo de visión limitado o en simulaciones de exploración radiológica, descubriendo fracturas con solo el 12 % de los píxeles.
- Educación e investigación en IA médica: el cuaderno de Colab en T4 y la demo Gradio permiten reproducir experimentos de JEPA y aprendizaje auto-supervisado en radiografías sin infraestructura dedicada.
- Benchmark de métodos auto-supervisados: sirve como referencia para comparar enfoques JEPA frente a ViT entrenados con etiquetas en tareas de detección de anomalías médicas.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| FracAtlas test oficial (en dominio) | AUROC de imagen zero-shot (v1 / v2) | 0,7354 / 0,7271 (supera a ViT desde cero con 100 % de etiquetas: 0,7084) |
| FracAtlas test oficial (polígonos COCO) | AUROC de píxel zero-shot (completo / primer plano) | 0,9050 / 0,8634 (p = 4,4e-12) |
| FracAtlas no-hardware (622 escaneos) | Pointing@tol frente a residual de píxel | 9,0 % frente a 0,3 % (30x sobre el espacio de píxeles) |
| Sonda congelada few-shot (5 % = 29 fracturas) | AUROC en test oficial | 0,7561 (supera a ViT desde cero con 100 % de etiquetas y 20x menos etiquetas) |
| Stanford MURA (600 externos disjuntos) | AUROC bruto -> +200 escaneos sanos de destino (15 s) | 0,586 -> 0,663 (AP 0,549 -> 0,673) |
| NIH ChestX-ray14 (600 pulmones, cross-organ) | AUROC bruto -> +200 escaneos sanos de destino (15 s) | 0,581 -> 0,624 |
| Virtual Eye (b v2, 8 vistazos, ~12 % píxeles) | Tasa de descubrimiento de fracturas | 63,5 % (uniforme: 50,8 %, aleatorio: 42,9 %) |

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento completo se realizó en una RTX 3050 de 4 GB; los pesos del predictor (14,5 MB), el banco de parches (5,7 MB) y el modelo de mundo (33,8 MB) suman menos de 100 MB, aunque el codificador DINOv2 congelado y las activaciones a 448x448 dominan el consumo (estimación no disponible en la información proporcionada).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor valida Google Colab con T4 gratuita.
- Cabe en GPU de consumo: sí, en RTX 3050 (4 GB) y superiores; también en T4 de Colab.
- Opciones de despliegue: PyTorch nativo, Gradio (`app.py`), cuaderno de Colab (`bonejepa_colab.ipynb`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión).
- Latencia y throughput: no disponibles; la adaptación a nuevo dominio con 200 escaneos sanos tarda 15 segundos según la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BoneJEPA | JEPA sobre DINOv2 congelado | no disponible (pesos < 100 MB) | Imagen 448x448 | AUROC imagen 0,7354; AUROC píxel 0,9050 en FracAtlas | MIT | Hugging Face (surieatsburi/BoneJEPA-weights) |
| ViT desde cero (100 % etiquetas) | Vision Transformer supervisado | no disponible | no disponible | AUROC imagen 0,7084 en FracAtlas | no disponible | referencia citada en la model card |
| DINOv2 (codificador base) | Vision Transformer auto-supervisado | no disponible | no disponible | no disponible (usado como extractor congelado) | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada; la comparativa se limita a la referencia al ViT desde cero con etiquetas completas que aparece en la model card.

## Limitaciones y advertencias

- Prototipo de investigación: el propio autor indica explícitamente que no está destinado a diagnóstico clínico.
- Entrenado solo con 2.710 radiografías sanas; el rendimiento puede degradarse en distribuciones de imagen, equipos o anatomías no representadas.
- Riesgo de falsos positivos y negativos: el AUROC de imagen zero-shot (0,7354) es moderado y no equivale a precisión clínica; la tasa de descubrimiento del ojo virtual es del 63,5 %, lejos de ser exhaustiva.
- Sin etiquetas de fractura en entrenamiento: el modelo no distingue tipos de fractura ni gravedad, solo desviaciones respecto a la norma sana.
- Dependencia de un codificador DINOv2 congelado y de un banco de parches sanos calibrado; cambios en la población de referencia pueden requerir recalibración.
- Licencia MIT: permite uso comercial, pero el aviso de "research prototype only" y la ausencia de validación regulatoria (marcado CE, FDA) limitan su uso en producción clínica.
- No hay información sobre sesgos demográficos, equidad entre grupos de edad o sexo, ni sobre idiomas (modelo puramente visual).
- No se han publicado datos de latencia, throughput ni requisitos de memoria detallados más allá de la GPU de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/surieatsburi/BoneJEPA-weights
- Demo en vivo (Space): https://huggingface.co/spaces/surieatsburi/BoneJEPA
- Cuaderno de Colab: https://huggingface.co/surieatsburi/BoneJEPA-weights/blob/main/bonejepa_colab.ipynb
- Autor en X: https://x.com/surieatsburi
- Cita BibTeX (en la model card): Sunkara, S. (2026). BoneJEPA: Normative Latent Surprise and Active Foveated World Models for Zero-Shot Radiographic Fracture Localization.
