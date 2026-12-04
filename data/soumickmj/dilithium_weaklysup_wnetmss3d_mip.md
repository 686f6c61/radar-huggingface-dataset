# soumickmj/DILITHIUM_WeaklySup_WNetMSS3D_MIP

## Resumen

DILITHIUM es un modelo de segmentación de vasos cerebrales en imágenes de angiografía por resonancia magnética (MRA) Time-of-Flight (TOF) a 7 Tesla, desarrollado por Soumick Majumdar (soumickmj) en el marco del proyecto DILITHIUM. El modelo resuelve la segmentación 3D de vasos sanguíneos cerebrales a partir de volúmenes de alta resolución (0,3 mm isotrópico), un problema clásico de imagen médica donde las anotaciones completas son costosas y escasas. La relevancia del trabajo radica en su enfoque de aprendizaje débilmente supervisado: entrena con una pérdida calculada sobre la proyección de máxima intensidad (MIP) axial de la anotación, en lugar de requerir máscaras 3D completas.

Técnicamente, se trata de una red WNet 3D (MSS WNet) con codificador-decodificador y conexiones de salto multi-escala, que produce cinco canales softmax y un mapa sigmoide auxiliar. El repositorio contiene cinco checkpoints, uno por pliegue de validación cruzada de 5 folds sobre 14 volúmenes del dataset StudyForrest 7T TOF-MRA con anotaciones SMILE-UHURA. Cada checkpoint incluye su propia regla de binarización calibrada (`postprocessing.json`), un aspecto crítico porque la binarización libre de etiquetas no funciona con estos pesos.

El modelo es relevante ahora para investigadores en neuroimagen que necesitan segmentar vasculatura cerebral en 7T sin disponer de anotaciones 3D densas, y como referencia reproducible de aprendizaje débilmente supervisado en segmentación médica 3D. Su licencia Apache 2.0 y la publicación de los pesos junto al código facilitan la reutilización, aunque el rendimiento está acotado a la modalidad y resolución específicas del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WNet 3D (MSS WNet) con codificador-decodificador y conexiones multi-escala |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión 3D; parches de 32x32x32 vóxeles) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no aplica (modelo de imagen médica, sin capacidades de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` por pliegue) + `config.json` + `postprocessing.json` |

## Arquitectura y entrenamiento

La arquitectura es una WNet 3D multi-escala (MSS WNet) que opera sobre parches de 32x32x32 vóxeles. El codificador genera cinco canales de salida softmax (`c0` a `c4`) y un mapa sigmoide de un solo canal (`feat`). En inferencia se desliza el codificador con solapamiento de 16 vóxeles y se promedian las predicciones solapadas, lo que suaviza los artefactos de borde entre parches.

El entrenamiento usa el dataset StudyForrest 7T TOF-MRA (0,3 mm isotrópico) con anotaciones SMILE-UHURA, con validación cruzada de 5 folds sobre 14 volúmenes. La pérdida combina una Focal Tversky (peso 0,1) calculada sobre la MIP axial (z) de la anotación —de ahí la supervisión débil— y una pérdida de reconstrucción perceptual (peso 1,0). Se entrenó 50 epochs con learning rate 1e-4, batch size 15, 8.000 parches por epoch, normalización min-max por parche a [0, 1], pre-umbral de histograma al 3 %, precisión mixta y recorte de gradiente con norma 1. Se publica el checkpoint con menor pérdida de validación de cada fold (epochs 32 a 49 según el fold).

La innovación principal es la supervisión débil vía MIP: no se necesita la máscara 3D completa, solo su proyección axial. Además, cada fold incluye una regla de binarización calibrada sobre dos o tres volúmenes anotados de validación, y una alternativa de calibración 2D sin etiquetas 3D que fija el umbral por volumen para que la máscara final contenga una fracción de vasos esperada de aproximadamente el 1,1 % de los vóxeles.

## Capacidades

- Segmentación 3D de vasos cerebrales en MRA TOF a 7T con resolución isotrópica de 0,3 mm.
- Producción de mapas de probabilidad multicanal (5 canales softmax) y un mapa de características sigmoide.
- Inferencia por parches con solapamiento y promediado, adecuada para volúmenes completos.
- Binarización calibrada por fold mediante cuantiles por volumen y reglas de polaridad específicas.
- Alternativa de calibración sin etiquetas 3D basada en MIP axiales y fracción de vasos esperada.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión médica 3D.
- No dispone de modo thinking, visión 2D general, audio ni generación de texto.

## Casos de uso

- Segmentación de vasculatura cerebral en estudios de 7T TOF-MRA: el modelo procesa volúmenes completos por parches de 32x32x32 con solapamiento de 16 vóxeles, generando máscaras de vasos útiles para análisis morfológico y volumétrico.
- Investigación en neuroimagen con anotaciones escasas: al entrenar con supervisión débil sobre MIP axial, permite reutilizar el modelo en estudios donde solo existen proyecciones 2D anotadas, reduciendo el coste de etiquetado.
- Preprocesado para pipelines de análisis vascular: las máscaras binarias calibradas pueden alimentar herramientas posteriores de esqueletonización, medición de diámetros o cuantificación de densidad vascular.
- Reproducción de resultados académicos: los cinco checkpoints por fold y las reglas de binarización permiten replicar exactamente los resultados del paper DILITHIUM en los volúmenes de test.
- Evaluación de métodos de aprendizaje débilmente supervisado: sirve como baseline reproducible para comparar nuevas estrategias de supervisión parcial en segmentación médica 3D.
- Detección de artefactos de adquisición: el modelo muestra una caída marcada de Dice en volúmenes con artefactos wrap-around (35,0 frente a 60,9), lo que puede usarse como señal de control de calidad en la adquisición.
- Calibración sin etiquetas 3D: la ruta `alternative_2d_calibration` permite desplegar el modelo en nuevos volúmenes sin anotaciones 3D, fijando el umbral por fracción de vasos esperada.

## Benchmarks y rendimiento

Resultados del paper con binarización calibrada con etiquetas (Dice mediana [IQR] sobre folds x volúmenes):

| Escenario | Segmentaciones | Dice mediana [IQR] |
|---|---|---|
| Tres volúmenes de test sin artefactos | 15 | 60,9 [55,2, 64,6] |
| Volumen de test con artefactos wrap-around | 5 | 35,0 [32,6, 35,9] |

Resultados con la calibración alternativa 2D sin etiquetas 3D:

| Escenario | Dice mediana [IQR] |
|---|---|
| Volúmenes de test sin artefactos | 56,9 [55,0, 64,4] |
| Volumen de test con artefactos wrap-around | 36,1 [33,3, 36,5] |

Dice de validación por fold (mediana):

| Fold | Volúmenes de validación | Epoch del checkpoint | Regla de binarización | Dice mediana |
|---|---|---|---|---|
| fold0 | sub007, sub018, sub020 | 32 | c4 > q=0,993 | 47,4 |
| fold1 | sub015, sub009, sub012 | 48 | c0 < q=0,993 | 52,8 |
| fold2 | sub005, sub011, sub008 | 48 | c1 < q=0,995 | 53,9 |
| fold3 | sub017, sub004, sub014 | 42 | c0 < q=0,997 | 53,7 |
| fold4 | sub006, sub019 | 49 | c1 < q=0,995 | 54,6 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a un modelo de segmentación de imagen médica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 5,6 GB e incluye cinco checkpoints; un solo fold cargado requiere una fracción de ese tamaño, pero no se especifica la huella exacta en memoria.
- GPU recomendadas: no disponible. El modelo usa precisión mixta en entrenamiento y opera sobre parches de 32x32x32, lo que sugiere requisitos moderados, pero no se publican recomendaciones concretas.
- Cabe en GPU de consumo: probablemente sí para un único fold, dado el tamaño reducido de los parches, pero no se confirma en la información disponible.
- Opciones de despliegue: carga vía `transformers` con `AutoModel.from_pretrained(..., subfolder="fold0", trust_remote_code=True)` y ejecución del codificador sobre parches; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre modelos comparables de segmentación de vasos en 7T TOF-MRA (parámetros, contexto, rendimiento, licencia). Los benchmarks publicados solo comparan el propio modelo entre folds y escenarios de artefactos. Por tanto, la comparativa con alternativas se indica como no disponible.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en MRA TOF a 7T con resolución de 0,3 mm; no es transferible a otras modalidades, campos o resoluciones sin reentrenamiento.
- La binarización libre de etiquetas (clúster arg-max más brillante u Otsu sobre `feat`) no funciona con estos pesos; es obligatorio usar la regla de `postprocessing.json` o la calibración 2D alternativa.
- El rendimiento cae drásticamente en volúmenes con artefactos wrap-around (Dice mediana de 35,0 frente a 60,9 en volúmenes sin artefactos).
- La calibración de umbrales se eligió sobre dos o tres volúmenes anotados de validación, lo que puede introducir sesgo hacia esa muestra concreta.
- La calibración 2D alternativa reduce el Dice en volúmenes sin artefactos (56,9 frente a 60,9) y no elimina la dependencia de la fracción de vasos esperada (aproximadamente 1,1 %).
- Riesgo de alucinación en el sentido de falsos positivos vasculares: el modelo puede generar segmentaciones espurias en regiones de bajo contraste o ruido, dado que la supervisión débil no penaliza directamente errores fuera de la MIP.
- Sesgos conocidos: no documentados en la información disponible; el dataset StudyForrest y las anotaciones SMILE-UHURA condicionan la distribución de los datos de entrenamiento.
- Licencia Apache 2.0: permite uso comercial y modificación, pero no se ofrecen garantías ni soporte; el uso clínico requiere validación regulatoria independiente.
- El modelo no ha sido validado para diagnóstico clínico; su uso en producción sanitaria exige evaluación prospectiva y cumplimiento normativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soumickmj/DILITHIUM_WeaklySup_WNetMSS3D_MIP
- Colección DILITHIUM (seis modelos): https://huggingface.co/collections/soumickmj/dilithium-3d-vessel-segmentation-in-7t-tof-mra-6b12f13ec7734f29334e6c21
- Código en GitHub: https://github.com/soumickmj/DILITHIUM
- Instrucciones paso a paso para segmentar datos propios: https://github.com/soumickmj/DILITHIUM#step-by-step-segmenting-your-own-data-with-the-trained-models
