# Wauplin/dummy-model-demo

## Resumen

`Wauplin/dummy-model-demo` es un repositorio de modelo ficticio publicado en Hugging Face Hub por el usuario Wauplin. No contiene un modelo entrenado ni una arquitectura real: su `model.safetensors` almacena 200 parámetros float32 generados aleatoriamente a partir de una distribución normal (media 0, desviación estándar 0,02, semilla 0), y su `config.json` contiene valores de relleno. El propio autor lo describe como un repositorio creado para probar la subida de un modelo y su model card al Hub mediante la CLI `hf`.

El repositorio no resuelve ningún problema de inferencia ni de investigación. Su relevancia es puramente instrumental: sirve como caso de prueba para validar herramientas del ecosistema Hugging Face, como descargas, subidas, parseo de model cards o integración con pipelines de CI. Cualquier evaluación de capacidades, rendimiento o despliegue carece de sentido con este artefacto.

No se dispone de información sobre arquitectura real, tamaño efectivo, contexto, idiomas o datos de entrenamiento, porque el modelo no fue entrenado ni diseñado para producir salidas significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | dummy (sin arquitectura real; el autor indica "no real architecture") |
| Parametros totales | 200 parametros float32 (embed.weight [16, 8], layers.0.weight [8, 8], layers.0.bias [8]) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) y config.json |

## Arquitectura y entrenamiento

El autor indica explicitamente que el modelo no tiene una arquitectura real. El repositorio contiene tres tensores con formas [16, 8], [8, 8] y [8], sumando 200 parametros float32 inicializados con valores aleatorios de una normal con media 0 y desviacion estandar 0,02 (semilla 0). El fichero `config.json` contiene valores de relleno (placeholders).

No existe entrenamiento: no hay datos de entrenamiento, procedimiento de entrenamiento, RLHF, DPO ni evaluacion. Los pesos no estan entrenados y el autor recomienda explicitamente no usar el modelo para inferencia, fine-tuning ni evaluacion, ya que no produce salidas con sentido.

## Capacidades

- Generacion de texto: no disponible; el modelo no produce salidas significativas.
- Razonamiento, codigo y matematicas: no disponible.
- Vision y audio: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, etiquetas think, etc.): no disponible.

El unico uso previsto por el autor es probar herramientas del Hub (descargas, subidas, parseo de model cards).

## Casos de uso

- Pruebas de descarga con la CLI `hf`: ejecutar `hf download Wauplin/dummy-model-demo` para validar que el flujo de descarga funciona correctamente en un entorno de desarrollo o CI.
- Validacion de subida de repositorios: usar el repo como destino de prueba para verificar que un pipeline de publicacion sube correctamente `config.json`, `model.safetensors` y la model card.
- Test de parseo de model cards: comprobar que las herramientas que leen metadatos (licencia, tags, cabecera YAML) interpretan correctamente un repositorio con campos como `dummy` y `test`.
- Integracion en tests automatizados del ecosistema Hugging Face: incluir el repo como fixture en pruebas de librerias que interactuan con el Hub, sin depender de un modelo real.
- Pruebas de cuantizacion o conversion de formatos: validar que herramientas como scripts de conversion de safetensors a otros formatos manejan correctamente tensores pequenos y configuraciones de relleno.
- Demostracion de estructura minima de repositorio: servir como plantilla para mostrar a nuevos usuarios que ficheros componen un repo de modelo en el Hub.

En ninguno de estos casos el modelo realiza inferencia real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que no existen resultados de evaluacion para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo no esta pensado para inferencia. Los 200 parametros float32 ocupan aproximadamente 800 bytes, pero no se debe inferir nada a partir de ese dato.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU consumer: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; el autor desaconseja su uso para inferencia.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No existen modelos comparables porque el repositorio no implementa un modelo funcional. Cualquier comparacion con modelos reales del Hub seria enganosa.

## Limitaciones y advertencias

- Los pesos son aleatorios y no estan entrenados; cualquier salida carece de sentido.
- El `config.json` contiene valores de relleno, no una configuracion funcional.
- El autor prohibe explicitamente su uso para inferencia, fine-tuning o evaluacion.
- No hay datos de entrenamiento, evaluacion ni idiomas soportados.
- La licencia MIT permite uso comercial del codigo y los ficheros, pero eso no implica que el artefacto tenga utilidad tecnica.
- No debe usarse como referencia de tamano, arquitectura o rendimiento para estimar requisitos de hardware.
- El recuento de parametros debe tratarse con cautela: 200 parametros es el dato declarado en la model card, no un tamano de modelo funcional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wauplin/dummy-model-demo
