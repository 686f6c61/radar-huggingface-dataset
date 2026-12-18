# scragnog/Ace-Step-1.5-DreamVAE-GGUF

## Resumen

Ace-Step-1.5-DreamVAE-GGUF es una conversión a formato GGUF del decodificador DreamVAE de daydreamlive, empaquetado como VAE intercambiable para el proyecto HOT-Step-CPP. Se trata de un componente de audio, no de un modelo de lenguaje: sustituye el decodificador original de ACE-Step 1.5 por una versión más pequeña y rápida que opera sobre los latentes del mismo modelo.

El repositorio incluye un único archivo `vae-DreamVAE-F32.gguf` con los pesos del decodificador DreamVAE en precisión F32 sin modificar. El codificador se mantiene byte a byte del ACE-Step 1.5 original, de modo que el archivo funciona en cualquier punto donde se cargue un VAE, incluidas las tareas de cover y restyle.

Su relevancia es práctica: permite acelerar la fase de decodificación de audio en pipelines de generación musical con ACE-Step 1.5 dentro de HOT-Step-CPP, con una ganancia medida de 1,29x a 1,42x frente al decodificador estándar. El autor advierte de que no se ha realizado ninguna prueba de escucha, por lo que la variante es opcional y nunca la predeterminada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador VAE para latentes de ACE-Step 1.5 (no disponible el detalle interno) |
| Parametros totales | 135.971.458 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica, modelo de audio) |
| Tipos de cuantizacion | F32 (unico archivo publicado) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un VAE (autoencoder variacional) orientado a audio que actúa como decodificador de los latentes producidos por ACE-Step 1.5. El repositorio no documenta la arquitectura interna del decodificador DreamVAE ni los datos de entrenamiento empleados por daydreamlive para producirlo.

La innovación relevante es el empaquetado: el decodificador DreamVAE se convierte a GGUF en F32 mediante el script `engine/tools/convert-dreamvae.py` del repositorio HOT-Step-CPP, mientras que el codificador se conserva idéntico al de ACE-Step 1.5. El autor reporta una relación señal-ruido de 67,6 dB frente al decodificador PyTorch original sobre los mismos latentes, y una decodificación entre 1,29x y 1,42x más rápida que el decodificador estándar. El hash SHA-256 del `model.safetensors` original empieza por `41141656` y el del archivo de salida es `b4bd7a442db369f6aeb22394ba3235d29adde096c1d6936fbcbd6c81ffdef43d` (375.350.304 bytes).

## Capacidades

- Decodificación de latentes de audio de ACE-Step 1.5 a forma de onda.
- Compatibilidad como VAE intercambiable en HOT-Step-CPP, incluidas las tareas de cover y restyle.
- Codificación mediante el codificador original de ACE-Step 1.5, conservado byte a byte.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- No dispone de capacidades multilingües ni de modo de razonamiento.

## Casos de uso

- Generación musical con ACE-Step 1.5 en HOT-Step-CPP: sustituir el decodificador estándar por este GGUF para reducir el tiempo de la fase de decodificación entre un 29 % y un 42 % según la medición del autor.
- Pipelines de audio en C++ con GGUF: integrar el decodificador en entornos donde el formato GGUF simplifica la carga de pesos respecto a safetensors.
- Tareas de cover y restyle: al conservar el codificador original, el archivo puede usarse en los flujos que requieren codificar audio de entrada y decodificar latentes resultantes.
- Evaluación comparativa de decodificadores: emplear el archivo como variante opcional para medir fidelidad (67,6 dB SNR) y velocidad frente al decodificador estándar en un mismo conjunto de latentes.
- Prototipado de bajo consumo: el empaquetado en F32 de un decodificador más pequeño que el original facilita pruebas en máquinas con recursos limitados.
- Verificación de integridad en producción: los hashes publicados permiten validar que el archivo cargado corresponde exactamente a la conversión documentada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| SNR frente al decodificador PyTorch original | 67,6 dB |
| Velocidad de decodificación frente al decodificador estándar | 1,29x a 1,42x |
| Prueba de escucha | no realizada |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. El autor señala que la cifra de velocidad está muy por debajo de la publicada por el upstream con TensorRT.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 375.350.304 bytes (aproximadamente 0,35 GB) en F32; la VRAM necesaria para inferencia no está documentada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño del archivo es plausible en GPUs de consumo, pero no hay datos que lo confirmen.
- Opciones de despliegue: HOT-Step-CPP (repositorio del autor); no se documentan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en términos absolutos; solo se reporta la mejora relativa de 1,29x a 1,42x.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ace-Step-1.5-DreamVAE-GGUF | Decodificador VAE de audio | 135.971.458 | GGUF (F32) | Apache-2.0 | Conversion de DreamVAE para HOT-Step-CPP |
| daydreamlive/DreamVAE | Decodificador VAE de audio | no disponible | safetensors | Apache-2.0 | Modelo base upstream |
| Decodificador estandar de ACE-Step 1.5 | Decodificador VAE de audio | no disponible | no disponible | no disponible | Referencia de velocidad y fidelidad |

## Limitaciones y advertencias

- No se ha realizado ninguna prueba de escucha; la calidad perceptual del audio decodificado no está validada.
- El autor lo marca como variante opcional y nunca predeterminada.
- La mejora de velocidad reportada (1,29x a 1,42x) es muy inferior a la cifra publicada por el upstream con TensorRT.
- Solo se publica una cuantización en F32; no hay versiones cuantizadas de menor precisión.
- El repositorio tiene 0 descargas y 0 likes, y no se documentan idiomas ni pipeline.
- Es un componente de audio, no un modelo de lenguaje: no debe evaluarse con criterios de LLM.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base daydreamlive/DreamVAE.

## Enlaces

- Hugging Face: https://huggingface.co/scragnog/Ace-Step-1.5-DreamVAE-GGUF
- Modelo base DreamVAE: https://huggingface.co/daydreamlive/DreamVAE
- Repositorio HOT-Step-CPP: https://github.com/scragnog/HOT-Step-CPP
- Script de conversión: https://github.com/scragnog/HOT-Step-CPP/blob/master/engine/tools/convert-dreamvae.py
