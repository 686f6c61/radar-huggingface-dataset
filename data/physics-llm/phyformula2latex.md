# Physics-LLM/PhyFormula2LaTeX

## Resumen

PhyFormula2LaTeX es un modelo de reconocimiento de formulas fisicas a LaTeX desarrollado por el colectivo Physics-LLM. Se trata de un ajuste fino por LoRA sobre UniRec-0.1B (`topdu/unirec-0.1b`, Apache-2.0), un modelo de reconocimiento de texto en imagenes de aproximadamente 0,1 mil millones de parametros. El modelo recibe como entrada una imagen recortada de una formula fisica y genera la expresion LaTeX correspondiente.

La relevancia del modelo reside en su especializacion: frente a un OCR generico, se ha entrenado sobre 34.912 recortes de formulas extraidos de articulos de fisica de arXiv con sus etiquetas LaTeX, lo que le permite manejar notacion matematica compleja (subindices, superindices, integrales, matrices, simbolos griegos) con mayor fidelidad. Ademas, el autor aplica una poda de vocabulario que reduce el tamano del tokenizador de 56.371 a 11.692 tokens manteniendo la salida identica en 10.523 de 10.525 formulas de prueba, lo que reduce coste de decodificacion y memoria.

El modelo se publica bajo licencia Apache-2.0 y su uso requiere el codigo de UniRec de OpenOCR (`openocr-python`) junto con `transformers` y `peft`. No es un modelo de proposito general: es una herramienta de conversion imagen-a-LaTeX orientada a pipelines de digitalizacion de literatura cientifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UniRec-0.1B (encoder de vision + decoder transformer) con adaptador LoRA en el decoder |
| Parametros totales | ~0,1 mil millones (modelo base UniRec-0.1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en fp32 para el ajuste; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | no disponible (la salida es LaTeX, independiente del idioma natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.pth` (modelo base podado) y `unirec_adapter_model.safetensors` (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo parte de UniRec-0.1B, un reconocedor de texto en imagenes de tipo encoder-decoder: un encoder de vision procesa la imagen de la formula y un decoder autoregresivo genera la secuencia de tokens LaTeX. Sobre esta base se aplican dos transformaciones. Primero, una poda de vocabulario que reduce el tokenizador de 56.371 a 11.692 tokens; segun el autor, el modelo original y el podado producen la misma salida en 10.523 de 10.525 formulas de fisica evaluadas. Segundo, un ajuste fino con LoRA sobre las capas de atencion y feed-forward del decoder, con rango 32, alpha 64, dropout 0,0628, tasa de aprendizaje 4,83e-4, weight decay 0,1, label smoothing 0,1, 5 epocas y precision fp32. El encoder de vision, los embeddings y la cabeza de salida permanecen congelados. Se conserva la epoca con menor perdida de validacion.

Los datos de entrenamiento son recortes de formulas de articulos de fisica de arXiv con etiquetas LaTeX: 34.912 ejemplos de entrenamiento, 4.988 de validacion y 9.975 de prueba. El dataset no se incluye en el repositorio. No se documenta el numero de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades

- Reconocimiento de formulas fisicas y matematicas en imagenes y conversion a LaTeX.
- Manejo de notacion cientifica compleja: subindices, superindices, fracciones, integrales, sumatorios, matrices y simbolos griegos.
- Generacion de LaTeX normalizable mediante un encoder externo de normalizacion (parte de la aplicacion PHYStruct, no incluido en los pesos).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues de lenguaje natural: la salida es codigo LaTeX.
- No dispone de modo thinking, vision general, audio ni otras capacidades especiales mas alla de la conversion imagen-a-LaTeX.

## Casos de uso

- Digitalizacion de literatura cientifica: procesar recortes de formulas de PDFs de fisica y generar LaTeX para reconstruir articulos en formato editable, aprovechando el entrenamiento especifico sobre arXiv.
- Construccion de bases de datos de formulas: extraer y normalizar expresiones matematicas de grandes corpus para indexacion y busqueda semantica de ecuaciones.
- Asistencia a la edicion cientifica: convertir capturas de formulas manuscritas o impresas en codigo LaTeX listo para pegar en un manuscrito, reduciendo el trabajo manual de transcripcion.
- Pipelines de accesibilidad: generar descripciones LaTeX de formulas para lectores de pantalla y herramientas de sintesis de voz orientadas a contenido cientifico.
- Preprocesado para modelos de razonamiento matematico: producir LaTeX estructurado a partir de imagenes que alimente a un LLM mayor para resolucion simbolica o verificacion.
- Digitalizacion de apuntes y examenes: convertir fotografias de formulas fisicas en LaTeX para su incorporacion a plataformas de ensenanza o bancos de ejercicios.
- Control de calidad de conversiones previas: usar la salida del modelo como referencia para detectar errores en transcripciones LaTeX existentes mediante comparacion normalizada.

## Benchmarks y rendimiento

Resultados sobre 9.975 formulas de prueba, segun la model card:

| Medida | Valor |
|---|---|
| Misma formula tras normalizacion LaTeX, perfil "reading" | 53,9% |
| Misma formula tras normalizacion LaTeX, perfil "strict" | 48,1% |
| Coincidencia exacta, salida cruda (UniRec `RecMetric`) | 16,6% |
| Coincidencia exacta, UniRec-0.1B original bajo su protocolo base | 3,3% |

Ambas cifras de coincidencia exacta se calculan sobre el mismo split de prueba. El autor advierte que la diferencia no mide solo habilidad de lectura: el adaptador tambien ha aprendido el estilo de escritura de las etiquetas. La normalizacion LaTeX es un encoder externo de la aplicacion PHYStruct y no forma parte de los pesos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~0,1 mil millones de parametros en fp32 el modelo ocupa del orden de 0,4 GB, por lo que cabe en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; una RTX 3060, RTX 4090 o T4 es mas que suficiente. Para lotes grandes, A100 o H100 aportan throughput adicional.
- Cabe en GPU consumer: si, practicamente en cualquier GPU dedicada de los ultimos anos.
- Opciones de despliegue: requiere el codigo de UniRec de OpenOCR (`openocr-python`) junto con `transformers` (probado con 4.49.0) y `peft` (probado con 0.14.0). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhyFormula2LaTeX | ~0,1 B | no disponible | Formula fisica a LaTeX (LoRA sobre UniRec-0.1B) | Apache-2.0 | Hugging Face |
| UniRec-0.1B (`topdu/unirec-0.1b`) | ~0,1 B | no disponible | Reconocimiento de texto en imagenes generico | Apache-2.0 | Hugging Face |
| Pix2Text / LaTeX-OCR (referencia generica) | no disponible | no disponible | Formula matematica a LaTeX | varía | Hugging Face / GitHub |

La comparativa con alternativas especificas de formula-a-LaTeX no esta disponible en la informacion proporcionada; los datos de rendimiento de terceros no se incluyen en la model card.

## Limitaciones y advertencias

- El rendimiento medido es moderado: 53,9% en el perfil "reading" y 48,1% en "strict" tras normalizacion, y solo 16,6% de coincidencia exacta en salida cruda. No es adecuado para produccion sin revision humana o verificacion posterior.
- El adaptador ha aprendido el estilo de escritura de las etiquetas LaTeX del dataset, lo que puede inflar la percepcion de calidad en comparacion con la fidelidad real de lectura.
- La normalizacion LaTeX necesaria para interpretar los resultados es un componente externo (PHYStruct) y no se incluye en los pesos, lo que complica la reproducibilidad.
- La carga del adaptador es fragil: los pesos se llaman `unirec_adapter_model.safetensors`, por lo que `PeftModel.from_pretrained` no los encuentra; hay que crear el adaptador desde `adapter_config.json` y cargar con `set_peft_model_state_dict`. Una carga no estricta que no coincida con ninguna clave deja pesos aleatorios sin error.
- Depende del codigo de UniRec de OpenOCR y de versiones concretas de `transformers` y `peft`; cambios de version pueden romper la carga.
- El dataset de entrenamiento no se publica, lo que limita la auditoria de sesgos y la reproduccion.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos; al ser un modelo de conversion, el riesgo principal es generar LaTeX sintacticamente valido pero semanticamente incorrecto.
- La licencia Apache-2.0 permite uso comercial, pero al derivar de UniRec-0.1B conviene verificar las condiciones del modelo base y del codigo OpenOCR.
- No se documentan idiomas soportados ni limitaciones de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/Physics-LLM/PhyFormula2LaTeX
- Modelo base UniRec-0.1B: https://huggingface.co/topdu/unirec-0.1b
- Repositorio OpenOCR: https://github.com/Topdu/OpenOCR
