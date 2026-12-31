# uezo/maid-k2-3481-chibi-tts

## Resumen

AI Maid K2-3481 es un modelo de síntesis de voz (text-to-speech) en japones desarrollado por uezo, pensado para la libreria chibi-tts y su runtime ligero chibi-runtime. Se trata de una voz sintetica disenada a partir de una descripcion textual, sin imitar a ninguna persona real, y distribuida en tres formatos que comparten un mismo checkpoint: GGUF INT4 de 3,10 MB, GGUF INT8 de 5,05 MB y FP32 en safetensors de 18,15 MB.

El modelo resuelve la sintesis de voz japonesa en entornos con recursos muy limitados, incluidos navegadores y Node.js, gracias a la ejecucion via WebAssembly SIMD con chibi-runtime y a un modelo lector auxiliar llamado chibi-yomi (6,76 MB en INT4). Con 4.532.683 parametros y salida de audio mono a 24 kHz, resulta relevante por su huella minima —arrancando en 3,10 MB de pesos— y por ser un modelo derivado de chibi-tts bajo licencia Apache 2.0, lo que facilita su integracion en proyectos de asistencia conversacional en japones sin necesidad de infraestructura de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de sintesis de voz de chibi-tts; el modelo base es Style-Bert-VITS2 segun la model card) |
| Parametros totales | 4.532.683 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de TTS, no de texto generativo) |
| Tipos de cuantizacion | INT4 (GGUF, 3,10 MB), INT8 (GGUF, 5,05 MB), FP32 (safetensors, 18,15 MB) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo. Se sabe que es una voz para chibi-tts, libreria cuyo modelo base es simulacra-inc/chibi-tts, y que el modelo origen Style-Bert-VITS2 y el dataset de entrenamiento estan disponibles en el repositorio hermano maid-k2-3481-multilingual. La voz se disena a partir de una descripcion textual, con datos sinteticos y sin imitar a una persona real.

Los tres formatos distribuidos (INT4, INT8 y FP32) comparten un unico checkpoint y generan audio mono a 24 kHz. Los GGUF incluyen la configuracion de la voz para chibi-runtime; en FP32 es necesario mantener config.json junto a model.safetensors para que chibi-tts construya el modelo y seleccione la voz. La model card documenta un ajuste opcional de duraciones de fonemas para mejorar la naturalidad de las risas, aplicable en los tres formatos desde JavaScript o Python, y un parametro de velocidad (speed) ajustable en tiempo de sintesis.

## Capacidades

- Sintesis de voz japonesa (text-to-speech) con salida mono a 24 kHz.
- Ejecucion en navegador (WebAssembly SIMD) y en Node.js 22+ mediante chibi-runtime 0.6.0.
- Ejecucion en Python y PyTorch con el formato FP32 y la libreria chibi-tts.
- Ajuste de velocidad de habla en sintesis (speed), con valores orientativos de 0,9, 1,0 y 1,1.
- Ajuste opcional de duraciones de fonemas para afinar la prosodia de las risas.
- Soporte de una unica voz identificada como maid-k2-3481 (se selecciona automaticamente si se omite el parametro voice).
- Conversion de texto a lectura japonesa mediante el modelo auxiliar chibi-yomi.
- No es un modelo de texto generativo: no ofrece razonamiento, codigo, tool calling ni capacidades multilingues.

## Casos de uso

- Asistentes virtuales personales en japones: integracion en aplicaciones de gestion de tareas o recordatorios que necesitan una voz japonesa natural sin cargar un modelo grande; los 3,10 MB en INT4 permiten incluirlo en el propio bundle de la aplicacion.
- Personajes de videojuego o aplicaciones web: sintesis de dialogos de una mascota o asistente dentro del navegador via WebAssembly, con audio generado en el cliente sin servidor de inferencia.
- Lectura de notificaciones y resumenes en japones: en Node.js o en un backend ligero, el modelo puede leer mensajes, horarios y recordatorios a partir de texto con velocidad ajustable.
- Prototipado de interfaces conversacionales: permite a desarrolladores japoneses iterar sobre el diseno de experiencias de voz sin GPU, usando chibi-yomi para la conversion de lectura.
- Demos educativas de TTS en el navegador: por su tamano minimo y licencia Apache 2.0 es adecuado para ejemplos docentes de sintesis de voz en WebAssembly.
- Investigacion sobre datos sinteticos y audios de voz: la model card publica el dataset y el modelo Style-Bert-VITS2 de origen, lo que permite reproducir experimentos y comparar cuantizaciones INT4, INT8 y FP32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para las versiones GGUF, que se ejecutan en navegador o Node.js sobre CPU; la version FP32 (18,15 MB de pesos) puede ejecutarse en CPU o en GPU con PyTorch.
- GPU recomendadas: ninguna en particular; no se requiere GPU para INT4 ni INT8. Para FP32 puede usarse cualquier GPU compatible con PyTorch, aunque no se especifican modelos recomendados.
- Compatibilidad con GPU de consumo: no disponible; el diseno apunta a ejecucion en cliente (navegador con WebAssembly SIMD o Node.js 22+) y en Python/PyTorch.
- Opciones de despliegue: chibi-runtime 0.6.0 (JavaScript, navegador o Node.js) para GGUF INT4/INT8; chibi-tts con Python y PyTorch para FP32. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma cuantitativa. La model card usa como referencia una risa de cinco fonemas que a speed = 1.0 tarda 35 frames (aproximadamente 373 ms, sin pausas), lo que da una idea del control temporal de la sintesis.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maid-k2-3481-chibi-tts | 4.532.683 | GGUF INT4/INT8, safetensors | japones | Apache 2.0 | Hugging Face (uezo) |
| simulacra-inc/chibi-tts (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| maid-k2-3481-multilingual (Style-Bert-VITS2) | no disponible | no disponible | no disponible (fuente del dataset y modelo original) | no disponible | Hugging Face (uezo) |
| maid-k2-3481-tiny-voca | no disponible | no disponible | ingles (US) y chino mandarin | no disponible | Hugging Face (uezo) |

No se dispone de datos de rendimiento ni de parametros para los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Solo sintetiza japones; para ingles estadounidense y chino mandarin existe otro modelo del mismo autor (maid-k2-3481-tiny-voca).
- Contiene una unica voz (maid-k2-3481) y no soporta multiples hablantes; quien usara el identificador numerico 2 de la version anterior debe cambiarlo a 0 o al nombre de la voz.
- La voz es sintetica y se disena desde una descripcion textual; no imita a ninguna persona real.
- Las risas pueden sonar alargadas o planas y requieren un ajuste opcional de duraciones de fonemas para mayor naturalidad.
- La ejecucion en navegador exige WebAssembly SIMD y un bundler; en Node.js se requiere la version 22 o superior.
- La model card no documenta benchmarks, sesgos, tasas de alucinacion ni limites de duracion del texto de entrada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones de los componentes auxiliares (chibi-yomi, su diccionario y chibi-runtime) antes de distribuir en produccion.
- En FP32 es imprescindible conservar config.json junto a model.safetensors para que chibi-tts cargue correctamente el modelo y la voz.

## Enlaces

- Hugging Face: https://huggingface.co/uezo/maid-k2-3481-chibi-tts
- Modelo base chibi-tts: https://huggingface.co/simulacra-inc/chibi-tts
- Modelo lector chibi-yomi: https://huggingface.co/simulacra-inc/chibi-yomi
- Modelo y dataset de origen (Style-Bert-VITS2): https://huggingface.co/uezo/maid-k2-3481-multilingual
- Variante para ingles y chino (Tiny Voca): https://huggingface.co/uezo/maid-k2-3481-tiny-voca
- Repositorio chibi-tts: https://github.com/simulacra-inc/chibi-tts
- Repositorio chibi-runtime: https://github.com/simulacra-inc/chibi-runtime
- Datos de entrenamiento: https://huggingface.co/uezo/maid-k2-3481-chibi-tts/tree/main/training
- Documentacion de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
