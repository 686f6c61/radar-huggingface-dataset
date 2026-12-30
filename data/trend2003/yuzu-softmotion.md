# trend2003/yuzu-softmotion

## Resumen

Yuzu SoftMotion 2.1 es un modelo de síntesis de movimiento secundario en tiempo real desarrollado por el usuario trend2003 para el estudio de retratos 3D en navegador Goddess Collection, protagonizado por el personaje Mercury Yuzu. El modelo predice cómo se desplaza el tejido blando de un personaje cuando corre, gira o se detiene, tomando 24 controles por lado y devolviendo un campo de desplazamientos 3D de 9 × 9 a 1/60 de segundo.

Técnicamente es un modelo pequeño de convolución temporal: el checkpoint pesa 768.016 bytes y contiene 191.104 valores float32, de los cuales 175.552 son parámetros entrenables y 15.552 son valores de base fija. Cada lado del cuerpo mantiene un historial de movimiento independiente, seis controles de forma, inmersión y carga en el antebrazo.

Su relevancia radica en que resuelve la animación de física blanda en el navegador con Three.js y WebGL sin simulación física completa, lo que permite a artistas y desarrolladores web integrar movimiento secundario plausible en tiempo real sobre GPU de consumo. El modelo se publica en formato safetensors con librería PyTorch y cuenta con una demo interactiva en un Hugging Face Space.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Convolucion temporal con base fija y salida de campo de desplazamientos 3D 9 × 9 |
| Parametros totales | 191.104 valores float32 (175.552 parametros entrenables + 15.552 valores de base fija) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (historial de movimiento temporal por lado, sin longitud documentada) |
| Tipos de cuantizacion | No disponible (checkpoint publicado en float32) |
| Idiomas soportados | No disponibles (modelo de movimiento, sin procesamiento de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | safetensors (768.016 bytes) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de convolución temporal especializada en movimiento secundario de tejido blando. Cada lado del personaje dispone de un historial de movimiento independiente, seis controles de forma, inmersión y carga en el antebrazo. La entrada consta de 24 controles por lado y la salida es un campo de desplazamientos 3D de 9 × 9 actualizado a 1/60 de segundo (60 Hz), lo que permite animación en tiempo real en el navegador mediante Three.js y WebGL.

El checkpoint contiene 175.552 parámetros entrenables y 15.552 valores de base fija. La model card menciona un modo «Adaptive spring blend» para comparar el asentamiento del cuerpo, pero no detalla el número de tokens, la composición del dataset de entrenamiento ni si se emplearon técnicas de RLHF o DPO, que no son aplicables a este tipo de modelo. No se han publicado detalles sobre la innovación técnica ni el proceso de entrenamiento más allá de la configuración del checkpoint.

## Capacidades

- Predicción de movimiento secundario de tejido blando en tiempo real a 60 Hz.
- Generación de campos de desplazamiento 3D de 9 × 9 a partir de 24 controles por lado.
- Historial de movimiento independiente por lado del cuerpo.
- Control de forma mediante seis parámetros por lado.
- Modelado de inmersión y carga en el antebrazo.
- Soporte de carga de pesos safetensors en Python/PyTorch y despliegue en Three.js/WebGL.
- No es un modelo de lenguaje: no soporta tool calling, generación de texto, visión ni capacidades multilingües.

## Casos de uso

- Atelíer de retratos 3D en navegador: integrado en Goddess Collection, el modelo permite a artistas congelar un paso de carrera, cambiar la carga y comparar el asentamiento del cuerpo con «Adaptive spring blend» activado o desactivado, sin salir del navegador.
- Animación de personajes en web: al ejecutarse sobre Three.js y WebGL con salida a 60 Hz, se puede incorporar a configuradores de personajes o portfolios interactivos donde el usuario orbita la cámara mientras el personaje se mueve.
- Simulación de carrera y giro: el modelo predice el movimiento del tejido al correr, girar o detenerse, útil para demos de animación de personajes en tiempo real sin motor de física completo.
- Prensa de moda virtual: la colección incluye 26 conjuntos, 68 poses y 11 escenas; el modelo permite previsualizar cómo se asienta la ropa durante poses como «Runway walk» o «fallSpin».
- Educación y divulgación técnica: como modelo pequeño de 191.104 valores, sirve para explicar convoluciones temporales y movimiento secundario en charlas o talleres.
- Prototipado de física blanda en GPU de consumo: su tamaño reducido permite experimentar con movimiento secundario en entornos de bajo coste antes de pasar a simuladores más pesados.
- Integración en pipelines de captura de poses: al aceptar 24 controles por lado, puede conectarse a datos de captura de movimiento para generar movimiento secundario plausible en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (768.016 bytes en float32); el consumo real depende de los buffers de historial temporal y del renderizado WebGL.
- GPU recomendadas: cualquier GPU compatible con WebGL 2.0; el modelo está pensado para ejecutarse en el navegador en telefonía móvil y sobremesa.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna, dado el tamaño reducido del checkpoint.
- Opciones de despliegue: Three.js y WebGL en navegador; PyTorch para carga de safetensors en Python; Hugging Face Space para demo interactiva.
- Latencia y throughput estimados: salida a 1/60 de segundo (60 Hz) en tiempo real; no se han publicado cifras de latencia ni throughput adicionales.

## Comparativa con modelos similares

No disponible: no se han identificado modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no consta la licencia del checkpoint, por lo que el uso comercial queda sujeto a la decisión del autor y requiere verificación previa.
- Ámbito muy específico: el modelo está diseñado para el personaje Mercury Yuzu y el estudio Goddess Collection; no hay evidencia de generalización a otros personajes o anatomías.
- No es un modelo de lenguaje: no admite texto, visión, tool calling ni otras capacidades fuera de la predicción de movimiento secundario.
- Idiomas no aplicables: al no procesar lenguaje, no hay soporte idiomático que evaluar.
- Datos de entrenamiento no documentados: no se detalla el dataset, el número de muestras ni el proceso de entrenamiento, lo que dificulta evaluar sesgos o generalización.
- Riesgo de artefactos: al ser un modelo de movimiento de 191.104 valores, puede producir artefactos en poses no vistas o configuraciones de forma extremas.
- Dependencia de WebGL: el despliegue en navegador requiere compatibilidad con WebGL y Three.js; en dispositivos sin aceleración gráfica el rendimiento puede degradarse.
- Sin benchmarks publicados: no hay métricas objetivas de calidad que permitan compararlo con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trend2003/yuzu-softmotion
- Hugging Face Space de demostración: https://huggingface.co/spaces/trend2003/yuzu-softmotion
- Lab interactivo SoftMotion: https://trend2003-yuzu-softmotion.static.hf.space/?motion=run&load=hybrid&view=map
- Pesos del modelo: https://huggingface.co/trend2003/yuzu-softmotion/resolve/main/model.safetensors?download=true
- Repositorio GitHub v2.1.0: https://github.com/trend29999/yuzu-softmotion/releases/tag/v2.1.0
- README en chino: https://huggingface.co/trend2003/yuzu-softmotion/blob/main/README.zh.md
- README en japonés: https://huggingface.co/trend2003/yuzu-softmotion/blob/main/README.ja.md
- Goddess Collection: https://uncensorcloud.com/goddess-collection/
- Mercury Yuzu: https://uncensorcloud.com/mercury-yuzu/?lang=en
- Documentación del personaje: https://huggingface.co/trend2003/yuzu-softmotion/blob/main/docs/goddess-collection.md
- Hoja de ruta: https://huggingface.co/trend2003/yuzu-softmotion/blob/main/docs/roadmap.md
- Informe de interés por personajes: https://huggingface.co/trend2003/yuzu-softmotion/blob/main/reports/character-interest.md
- Actualizaciones del estudio: https://uncensorcloud.com/goddess-collection/updates/
