# yexiyue/talechime-resources

## Resumen

`yexiyue/talechime-resources` es un repositorio de recursos en tiempo de ejecución de TaleChime y CastGlean, no un modelo único. Agrupa los artefactos ponderados y de frontend que la aplicación descarga por fichero individual, con revisión inmutable, tamaño y SHA-256, para reproducir la instalación sin clonar los 6,2 GB completos.

El repositorio sirve a cuatro backends de síntesis de voz en chino: Kokoro 1.1 Chinese (modelo acústico en Candle F32 y modelo de pronunciación g2pW en ONNX), CosyVoice3 (HiFT con tensores F0 en F64, tokenizador y configuración), IndexTTS 2.5 (pesos F32, tensores de características y grafos de normalización de texto con diccionario japonés) e WeTTS Baker (predicción de prosodia en mandarín en ONNX). También aloja los grafos compartidos de normalización WeText 0.1.0 en chino e inglés.

Su relevancia es de empaquetado y trazabilidad: cada componente conserva su licencia de origen (incluso la bilibili Model Use License Agreement para IndexTTS), de ahí la licencia compuesta *component-specific-licenses*. La información publicada solo cubre el idioma chino y el pipeline `text-to-speech`; no se documentan parámetros, contexto ni evaluaciones perceptivas de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección heterogénea: modelos acústicos Kokoro (Candle), vocoder HiFT (CosyVoice3), pesos IndexTTS 2.5, redes de prosodia y pronunciación en ONNX (WeTTS Baker, g2pW) y grafos de normalización de texto (WeText) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se documenta como MoE) |
| Longitud de contexto | No disponible (síntesis de voz por fragmentos; no se publica ventana) |
| Tipos de cuantizacion | No disponible de forma explícita; hay pesos F32 (Kokoro Candle, IndexTTS) y tensores F64 para F0 en CosyVoice3; el repositorio es ONNX + safetensors |
| Idiomas soportados | `zh` (chino); soporte de normalización chino-inglés mediante WeText; diccionario japonés incluido en el frontend de IndexTTS |
| Licencia | `other` — *component-specific-licenses* (cada componente mantiene sus términos de origen) |
| Formato de pesos | ONNX y safetensors; grafos y diccionarios auxiliares; tamaño total del repo 6,2 GB |

## Arquitectura y entrenamiento

No es un modelo entrenado por el autor, sino un almacén de recursos de inferencia. Kokoro 1.1 Chinese separa el modelo acústico (Candle, F32) y un modelo de pronunciación g2pW que se ejecuta en CPU con ONNX Runtime; ambos se resuelven mediante el manifiesto combinado g2pW, junto con el frontend de mandarín Misaki-zh-v1 y tablas de contexto g2pW. CosyVoice3 aporta un HiFT con tensores F0 en F64 y el tokenizador; IndexTTS 2.5 incluye pesos F32, tensores de características y grafos de normalización y diccionario japonés; WeTTS Baker provee predicción de prosodia en mandarín en ONNX y vocabulario, y WeText 0.1.0 aporta grafos de normalización para chino e inglés compartidos por CosyVoice3 e IndexTTS.

No hay información sobre datos de entrenamiento, número de tokens, composición del conjunto ni ajuste con RLHF o DPO: el repositorio solo documenta cómo se descargan los pesos y su procedencia (`PROVENANCE.json` por backend). Las mejoras técnicas publicadas son de empaquetado y determinismo: descargas por fichero con revisión fijada, tamaño y SHA-256, y separación de ejecución entre CPU (ONNX) y Candle para el modelo acústico.

## Capacidades

- Síntesis de voz (text-to-speech) en chino con cuatro backends alternativos: Kokoro 1.1 Chinese, CosyVoice3, IndexTTS 2.5 y WeTTS Baker.
- Pronunciación en mandarín mediante g2pW (grafía a fonemas) con tablas de contexto.
- Predicción de prosodia en mandarín (WeTTS Baker BERT, ONNX).
- Normalización de texto para chino e inglés (grafos WeText compartidos por CosyVoice3 e IndexTTS).
- Normalización y procesamiento del japonés limitado al diccionario incluido en el frontend de IndexTTS.
- Gestión de locutores: los presets originales de Kokoro provienen de los repositorios de origen declarados en el manifiesto de la aplicación; las voces, proyectos y grabaciones de referencia personalizadas se administran en local en la aplicación.
- Corpus de prueba del frontend en mandarín y casos de referencia g2pW para verificar la cadena de preprocesado (no miden calidad de escucha).
- No se documentan capacidades de razonamiento, generación de código, tool calling, agentes, visión, audio de entrada ni modo thinking.

## Casos de uso

- **Integración en la aplicación TaleChime/CastGlean:** instalación reproducible descargando cada fichero por URL de commit inmutable, tamaño y SHA-256, sin descargar los 6,2 GB completos ni requerir credenciales.
- **Síntesis de voz offline en escritorio:** el modelo acústico de Kokoro en Candle y la pronunciación g2pW en ONNX Runtime (CPU) permiten generar voz local sin GPU ni servicio externo.
- **Alternativa backend para generación de voz:** IndexTTS 2.5 con pesos F32 para obtener voces con sus términos de licencia propios, aislado del resto de componentes.
- **Prosodia en mandarín para pipelines de TTS:** WeTTS Baker BERT ONNX puede integrarse como etapa previa de predicción prosódica en arquitecturas personalizadas, separada de la síntesis.
- **Auditoría de software y cumplimiento:** la ruta `PROVENANCE.json` por backend y los ficheros de licencia individuales permiten verificar origen, hashes y términos de cada componente antes de redistribuirlo.
- **Validación de frontend de texto:** usar el corpus de prueba `fixtures.json` y las referencias `reference.json` de g2pW como pruebas de regresión de la conversión grafía-fonema y normalización de texto.
- **Base para voces personalizadas:** la aplicación conserva las grabaciones de referencia en local; el repositorio solo aporta los pesos y frontends, de modo que el Museo de voces puede gestionarse sin publicar audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el corpus de prueba en mandarín y los casos de referencia g2pW documentan comprobaciones del frontend y no miden calidad de escucha.

## Requisitos de hardware

- El repositorio completo ocupa 6,2 GB en disco; el tamaño de cada componente individual no se detalla en la información disponible.
- VRAM: no disponible. La inferencia conocida es mixta: modelo acústico de Kokoro en Candle y modelo de pronunciación g2pW en CPU con ONNX Runtime, por lo que parte del pipeline no requiere GPU.
- IndexTTS y CosyVoice3 no publican cifras de VRAM ni GPU recomendadas en esta información.
- GPU recomendadas: no disponible.
- Opciones de despliegue: la aplicación TaleChime resuelve los manifiestos de runtime; para los modelos ONNX se usa ONNX Runtime en CPU; para Kokoro se usa Candle. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de TTS de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Paradigma | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| `yexiyue/talechime-resources` | Repositorio de recursos de TTS (Kokoro, CosyVoice3, IndexTTS 2.5, WeTTS) | `zh` | Component-specific-licenses | Hugging Face, 6,2 GB, descarga por fichero |
| Kokoro 1.1 (versión incluida) | Modelo acústico + frontend | `zh` (usado aquí) | Notices de Kokoro/Misaki/g2pW | Incluido en este repo y en los repositorios de origen |
| CosyVoice3 (versión incluida) | TTS con HiFT | `zh` y normalización chino-inglés | Apache y PyTorch (notices de runtime) | Incluido en este repo |
| IndexTTS 2.5 (versión incluida) | TTS con pesos F32 | `zh` (frontend con japonés) | bilibili Model Use License Agreement | Incluido en este repo |

No se dispone de cifras comparativas de parámetros, contexto ni rendimiento para establecer una comparación cuantitativa entre estos backends en la información disponible.

## Limitaciones y advertencias

- No es un modelo entrenado: no se documentan parámetros, contexto, dataset ni benchmarks; las fichas estándar de rendimiento no están disponibles.
- Idiomas: solo `zh` declarado en metadatos; inglés y japonés aparecen únicamente en normalización de texto y diccionarios auxiliares, no como idiomas generative completos del TTS.
- Licencias heterogéneas y no uniformes: IndexTTS impone la bilibili Model Use License Agreement con aviso de obra derivada y términos de CAMPPlus y BigVGAN; Kokoro, Misaki, g2pW, CosyVoice3 y WeText tienen avisos propios. Es necesario conservar los ficheros de licencia y no asumir uso comercial libre del conjunto.
- Cualquier uso comercial debe revisarse componente a componente; la licencia `component-specific-licenses` no equivale a permisiva ni a copyleft.
- Riesgo de alucinación en el sentido de pronunciación o prosodia incorrecta: el propio README advierte de que los casos de referencia verifican el frontend y no la calidad de escucha, por lo que la salida puede contener errores fonéticos no detectados por esas pruebas.
- Dependencia de revisiones fijadas y hashes SHA-256: las enlaces de directorio sirven solo para navegar; una instalación reproducible debe usar el manifiesto de la versión de TaleChime.
- No se incluyen los presets originales de locutores de Kokoro, que provienen de los repositorios de origen del manifiesto.
- El repositorio registra 0 descargas y 0 likes, y su última actualización es del 26 de diciembre de 2026; el mantenimiento y la estabilidad de las rutas no están respaldados por métricas de uso.
- No se documentan sesgos lingüísticos ni de voz en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yexiyue/talechime-resources
- Licencias y avisos: https://huggingface.co/yexiyue/talechime-resources/blob/main/README.md#component-licenses
- Kokoro runtime: https://huggingface.co/yexiyue/talechime-resources/tree/main/kokoro
- Kokoro runtime-v3 (modelo acústico y g2pW): https://huggingface.co/yexiyue/talechime-resources/tree/main/kokoro/runtime-v3
- Kokoro provenance: https://huggingface.co/yexiyue/talechime-resources/blob/main/kokoro/runtime-v3/PROVENANCE.json
- Frontend de mandarín Misaki: https://huggingface.co/yexiyue/talechime-resources/tree/main/kokoro/misaki-zh-v1
- Tablas de contexto g2pW: https://huggingface.co/yexiyue/talechime-resources/tree/main/kokoro/g2pw-context-v1
- Corpus de prueba en mandarín: https://huggingface.co/yexiyue/talechime-resources/blob/main/kokoro/misaki-zh-v1/fixtures.json
- Referencias g2pW: https://huggingface.co/yexiyue/talechime-resources/blob/main/kokoro/g2pw-context-v1/reference.json
- CosyVoice3 runtime-v3: https://huggingface.co/yexiyue/talechime-resources/tree/main/cosyvoice3/runtime-v3
- CosyVoice3 provenance: https://huggingface.co/yexiyue/talechime-resources/blob/main/cosyvoice3/runtime-v3/PROVENANCE.json
- IndexTTS pesos: https://huggingface.co/yexiyue/talechime-resources/tree/main/indextts/runtime-v3
- IndexTTS licencia: https://huggingface.co/yexiyue/talechime-resources/blob/main/indextts/runtime-v3/LICENSE-INDEXTTS
- IndexTTS README de runtime: https://huggingface.co/yexiyue/talechime-resources/blob/main/indextts/runtime-v3/README.md
- IndexTTS frontend-v6: https://huggingface.co/yexiyue/talechime-resources/tree/main/indextts/frontend-v6
- IndexTTS provenance: https://huggingface.co/yexiyue/talechime-resources/blob/main/indextts/runtime-v3/PROVENANCE.json
- WeText 0.1.0: https://huggingface.co/yexiyue/talechime-resources/tree/main/shared/wetext-0.1.0
- Licencia de WeText: https://huggingface.co/yexiyue/talechime-resources/blob/main/shared/wetext-0.1.0/LICENSE
- WeTTS Baker: https://huggingface.co/yexiyue/talechime-resources/tree/main/wetts/baker-bert
- WeTTS Baker README: https://huggingface.co/yexiyue/talechime-resources/blob/main/wetts/baker-bert/README.md
- Licencia Apache 2.0 de WeTTS Baker: https://huggingface.co/yexiyue/talechime-resources/blob/main/wetts/baker-bert/LICENSE
- Colección de modelos WeNet en ModelScope: https://modelscope.cn/datasets/wenet/wetts_pretrained_models
