# nitpicky-app/pocket-tts-english

## Resumen
Pocket TTS English es una redistribucion en ONNX de 8 bits del modelo de sintesis de voz Pocket TTS desarrollado por Kyutai, publicada por nitpicky-app para que sus aplicaciones dispongan de un unico punto de descarga. No se trata de un modelo propio ni de un ajuste fino: la model card describe explicitamente una copia sin cambios de los ficheros que utiliza la funcion Read aloud de Nitpicky, con 0,2 GB de peso en el repositorio y exportacion realizada por KevinAHM a partir de kyutai/pocket-tts.

El modelo resuelve la generacion de voz en ingles a partir de texto en un formato compacto y ejecutable en local mediante ONNX, lo que facilita la integracion en aplicaciones de escritorio o moviles sin depender de servicios en la nube. Su relevancia es practica: empaqueta pesos cuantizados a 8 bits junto con voces con licencias verificables (VCTK, LibriVox y una voz actoral de Kyutai), aunque no aporta mejoras tecnicas sobre el modelo original.

Los datos disponibles se limitan a la model card y a los metadatos de Hugging Face. No hay informacion sobre arquitectura interna, numero de parametros, contexto ni benchmarks, por lo que la ficha refleja unicamente lo documentado.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (text-to-speech de Kyutai; artefacto exportado a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, en formato ONNX |
| Idiomas soportados | ingles (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
No se proporciona informacion sobre la arquitectura del modelo subyacente (por ejemplo, si emplea difusion, autoatencion o un modelo hibrido) ni sobre el proceso de entrenamiento, datos, numero de tokens o tecnicas de alineacion como RLHF o DPO. La model card indica unicamente que se trata de una exportacion a ONNX en 8 bits realizada por KevinAHM sobre kyutai/pocket-tts en la revision 58a6d00c, y que los ficheros se reutilizan sin modificacion alguna.

Las voces incluidas proceden de tres fuentes: el corpus VCTK de la Universidad de Edimburgo (Anna, Vera, Fantine, Paul, Eponine, George y Jane, CC BY 4.0), una voz actoral de Alba MacKenna para Kyutai (CC BY 4.0) y Bill Boerst de LibriVox (CC0), segun la revision a7056f50 de kyutai/pocket-tts-without-voice-cloning.

## Capacidades
- Sintesis de voz (text-to-speech) en ingles a partir de texto.
- Empaquetado en ONNX de 8 bits, orientado a inferencia local y ligera.
- Incluye un conjunto de voces pregrabadas con licencias documentadas.
- No se documentan capacidades de clonacion de voz (la variante de voces referenciada se denomina "without voice cloning").
- No se documentan capacidades de traduccion, razonamiento, codigo, vision ni tool calling.

## Casos de uso
- Lectura en voz alta dentro de aplicaciones: el modelo sirve para convertir articulos, notas o libros en audio en ingles, que es el proposito declarado de Nitpicky al distribuirlo.
- Asistentes de escritorio y moviles: al ser un ONNX cuantizado a 8 bits y de 0,2 GB, puede empaquetarse dentro de la aplicacion y ejecutarse sin conexion a internet.
- Accesibilidad: permite leer pantallas o documentos en voz alta para usuarios con dificultades visuales o de lectura, con varias voces disponibles.
- Generacion de audiolibros o narraciones: las voces con licencia permissive (CC BY 4.0 y CC0) permiten publicar contenido narrado con atribucion.
- Prototipos de interfaces conversacionales: sirve para acompanar respuestas de un chatbot en ingles con locucion sintetica sin coste de API.
- Pruebas de usabilidad en entornos sin red: un artefacto local y autocontenido permite validar features de audio en integracion continua o en dispositivos aislados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible; el repositorio ocupa 0,2 GB, por lo que el peso en disco es de ese orden.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no se confirma, aunque el tamano del artefacto sugiere que puede ejecutarse en hardware modesto.
- Opciones de despliegue: ONNX Runtime en local; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No hay modelos comparables documentados en la informacion proporcionada; ademas, no se dispone de parametros, contexto ni metricas de calidad para establecer una comparacion tecnica con otras soluciones de TTS como Piper o Coqui XTTS.

## Limitaciones y advertencias
- Solo soporta ingles; no se documenta soporte multilingue.
- Es una redistribucion sin cambios; no incorpora mejoras respecto a kyutai/pocket-tts, y cualquier problema del modelo original se hereda.
- No se documenta clonacion de voz ni control de emociones o prosodia.
- La licencia CC BY 4.0 exige atribucion; tambien debe respetarse la licencia CC BY 4.0 de las voces VCTK y la atribucion a KevinAHM por la exportacion ONNX.
- Los terminos de Kyutai prohiben imitar a personas sin su consentimiento y el uso enganoso, restriccion que se aplica al uso del modelo.
- No hay informacion sobre sesgos, riesgo de alucinacion o calidad de la voz sintetizada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y se creo el 2026-12-27, por lo que no existe validacion comunitaria.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/nitpicky-app/pocket-tts-english
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Exportacion ONNX: https://huggingface.co/KevinAHM/pocket-tts-onnx
- Voces sin clonacion: https://huggingface.co/kyutai/pocket-tts-without-voice-cloning
- Repositorio de la aplicacion Nitpicky: https://github.com/nitpicky-app/nitpicky
