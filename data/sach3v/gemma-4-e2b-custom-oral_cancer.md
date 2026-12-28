# sach3v/Gemma-4-e2b-custom-oral_cancer

## Resumen

ORCA-G4 es un ajuste fino de Gemma 4 E2B (la variante instruct de 2.000 millones de parametros de la familia Gemma 4 de Google) desarrollado por el usuario sach3v para la clasificacion de lesiones orales en imagen. El modelo se ha entrenado mediante LoRA y cuantizacion de 4 bits, y se distribuye junto a un detector YOLO11n en formato TensorFlow Lite para ejecutar un pipeline completo de cribado de lesiones orales de forma totalmente offline en un telefono movil. Fue creado para la Gemma 4 Good Hackathon.

El flujo de inferencia es encadenado: una fotografia pasa por un detector de objetos YOLO11n, que localiza la lesion; a continuacion se recorta a 224 x 224 píxeles y ese recorte se introduce en el modelo Gemma afinado, que realiza la clasificacion. El modelo base es google/gemma-4-E2B-it y el ajuste se ha realizado con un conjunto de datos muy reducido de imagenes orales.

Su relevancia radica en la demostracion de un caso de uso sanitario completo en el dispositivo (en el borde), sin conexion, lo que abre la puerta a herramientas de triaje y cribado en entornos con conectividad limitada. La licencia publicada es Apache 2.0 y el repositorio ocupa 3,2 GB, con los pesos del modelo en formato `.litertlm` y el detector en `.tflite` con cuantizacion int8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B, variante instruct), ajuste fino con LoRA |
| Parametros totales | aproximadamente 2.000 millones (E2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (cuantizacion aplicada en el ajuste fino); detector en int8 |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (formato LiteRT de Google); el detector en `.tflite` |

Otros datos tecnicos: el ajuste se ha realizado con LoRA sobre google/gemma-4-E2B-it, el tamano total del repositorio es de 3,2 GB, y los archivos incluidos son `model.litertlm` y `yolo11n_lesion_best_640_int8.tflite`.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Gemma 4 E2B-it (aproximadamente 2.000 millones de parametros) y se ha personalizado mediante ajuste fino con LoRA y cuantizacion de 4 bits, lo que reduce el peso en memoria para permitir la ejecucion en dispositivos moviles. El modelo resultante se empaqueta en formato `.litertlm`, el formato de LiteRT (antes TensorFlow Lite) de Google, disenado para inferencia en el dispositivo.

El componente de deteccion es YOLO11n (variante nano de YOLO11), recortado a 640 y cuantizado en int8 como `.tflite`. El detector y el clasificador se ejecutan en serie: el detector obtiene la region de la lesion y el recorte resultante de 224 x 224 se pasa a Gemma.

Los datos de entrenamiento proceden de un conjunto muy pequeno: 273 imagenes fuente divididas en 182 de entrenamiento, 44 de validacion y 47 de prueba, a partir de las cuales se generaron 362 recortes de lesion. Las metricas declaradas en la model card son de precision y recall. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del conjunto ni si hubo etapas de RLHF o DPO adicionales; el ajuste se presenta como LoRA y cuantizacion de 4 bits.

## Capacidades

- Clasificacion de recortes de imagen de lesiones orales (entrada de 224 x 224 píxeles) obtenidos tras el recorte del detector YOLO11n.
- Deteccion de lesiones orales sobre la imagen de entrada mediante el detector YOLO11n empaquetado como TensorFlow Lite int8.
- Ejecucion completamente offline en un telefono movil, sin necesidad de conexion a red.
- Procesamiento en el dispositivo con modelos de tamano reducido (Gemma 4 E2B en 4 bits mas detector nano).
- Capacidades generales heredadas del modelo base Gemma 4 E2B-it: generacion de texto y comprension de imagen (no detalladas en la informacion disponible para el caso ajustado).
- No se documentan de forma explicita soporte de tool calling, uso de agentes, modo de razonamiento extendido ni idiomas distintos del ingles para el ajuste; estos datos figuran como no disponibles.

## Casos de uso

- Cribado de lesiones orales en zona rural o sin conectividad: el pipeline YOLO11n mas Gemma E2B se ejecuta integramente en el telefono, de modo que un agente sanitario puede fotografiar una lesion y obtener una clasificacion orientativa sin cobertura de red ni transmision de datos a la nube.
- Triaje preliminar en programas de salud bucodental: el cliente captura una imagen, el detector localiza la lesion y el clasificador la categoriza para que el profesional decida el orden de revision, gracias a su ejecucion local y su reducida huella en memoria (modelo de 2.000 millones de parametros en 4 bits).
- Herramienta de apoyo para personal de atencion primaria con formacion limitada: el modelo, afinado sobre recortes de lesion con metricas de precision y recall, ofrece una segunda opinion automatica antes de derivar al paciente a un especialista.
- Telemedicina con privacidad reforzada: al no requerir salida de datos del dispositivo, el recorte de la lesion y la clasificacion permanecen en el telefono, lo que simplifica el cumplimiento de normativas de datos sanitarios.
- Investigacion y recopilacion de casos en campo: el modelo y el detector pueden usarse para anotar de forma automatica imagenes capturadas en estudios piloto, siempre que se revise manualmente la salida dado el bajo recall del detector.
- Integracion en aplicaciones moviles de empresa o ONG: el formato `.litertlm` y `.tflite` permite incrustar el modelo en aplicaciones Android sin infierencias en servidor, con el coste de almacenamiento del repositorio (3,2 GB completos).
- Demostracion y docencia en el ambito de la IA aplicada a la salud: el proyecto, desarrollado para la Gemma 4 Good Hackathon, sirve como ejemplo reproducible de flujo detector mas clasificador en el dispositivo con un modelo de aproximadamente 2.000 millones de parametros.

## Benchmarks y rendimiento

Se han publicado resultados para el detector YOLO11n (44 imagenes de validacion). No se han publicado resultados de benchmarks del clasificador Gemma ajustado en la informacion disponible.

| Metrica (detector YOLO11n, 44 imagenes de validacion) | Valor |
|---|---|
| mAP@50 | 0,553 |
| Precision | 0,856 |
| Recall | 0,479 |
| mAP@50-95 | 0,237 |

No hay comparativas publicadas con otros modelos para el clasificador ajustado.

## Requisitos de hardware

- Inferencia en telefono movil: el modelo se empaqueta en `.litertlm` (LiteRT) y el detector en `.tflite`, lo que confirma ejecucion en el dispositivo movil como objetivo principal. No se especifican modelos de telefono ni memoria RAM minimas.
- VRAM estimada: no disponible; un modelo de aproximadamente 2.000 millones de parametros en 4 bits ronda los 1,1-1,3 GB de pesos, cifra no confirmada en la documentacion del autor.
- GPU recomendadas: no disponible. Al distribuirse en formato `.litertlm`, no se documenta ejecucion en GPU de servidor (A100, H100) ni en RTX 4090.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: LiteRT/TensorFlow Lite en dispositivo (formatos `.litertlm` y `.tflite`). No se documenta vLLM, llama.cpp, Ollama ni TGI; la compatibilidad con estos runtimes es no disponible al no existir pesos en GGUF ni safetensors en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. Como referencia de categoria, el modelo base sobre el que se construye es google/gemma-4-E2B-it (familia Gemma 4, Google), del que hereda arquitectura y tamano; el dato de rendimiento comparativo frente a otros modelos no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ORCA-G4 (Gemma 4 E2B ajustado) | aproximadamente 2.000 millones | no disponible | Apache 2.0 | Hugging Face (21 descargas) |
| google/gemma-4-E2B-it (modelo base) | aproximadamente 2.000 millones | no disponible | no disponible en la informacion | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor indica que no es un dispositivo medico y que no diagnostica cancer; cualquier salida debe tratarse como apoyo orientativo, no como diagnostico clinico.
- El conjunto de datos es muy pequeno: 273 imagenes fuente (182/44/47) y 362 recortes de lesion, lo que aumenta el riesgo de sobreajuste y de generalizacion pobre a nuevas imagenes, camaras o iluminaciones.
- El detector falla aproximadamente en la mitad de las lesiones (recall 0,479 sobre 44 imagenes de validacion); un fallo del detector impide que el clasificador reciba el recorte, de modo que el pipeline completo hereda esa limitacion.
- La mAP@50-95 del detector es baja (0,237), lo que indica localizaciones imprecisas en muchos casos.
- Riesgo de alucinacion y de falsos positivos o negativos en el clasificador: no hay evaluacion publicada del clasificador Gemma ajustado en la informacion disponible.
- Idioma: el modelo declara solo ingles (`en`); su comportamiento en castellano u otros idiomas no esta documentado.
- Licencia Apache 2.0 declarada, favorable para uso comercial; aun asi, no se detallan las condiciones de uso del modelo base google/gemma-4-E2B-it en la informacion proporcionada.
- La advertencia del proyecto (no es dispositivo medico) debe mantenerse visible en cualquier despliegue, especialmente en entornos sanitarios.
- No se documentan sesgos demograficos ni estudios de equidad por tono de piel, sexo o grupo de edad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sach3v/Gemma-4-e2b-custom-oral_cancer
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio de codigo: https://github.com/SACHokstack/orca-g4-lesion-detection
