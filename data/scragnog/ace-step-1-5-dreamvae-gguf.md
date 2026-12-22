# scragnog/Ace-Step-1.5-DreamVAE-GGUF

## Resumen

Ace-Step-1.5-DreamVAE-GGUF es un paquete de pesos en formato GGUF que contiene el decodificador DreamVAE, un VAE (autoencoder variacional) alternativo para los latentes del modelo de generacion de audio ACE-Step 1.5. Lo publica el usuario scragnog como conversion del modelo original daydreamlive/DreamVAE (licencia Apache-2.0) para su uso como VAE intercambiable en el motor HOT-Step-CPP.

El paquete incluye un unico fichero, `vae-DreamVAE-F32.gguf`, con los pesos del decodificador DreamVAE en precision F32 sin modificar y el codificador original de ACE-Step 1.5 copiado byte a byte, de modo que puede cargarse en cualquier punto donde se espere un VAE, incluidas las tareas de cover y restyle. Su relevancia es practica: reduce el coste de decodificacion del VAE respecto al decodificador estandar de ACE-Step 1.5, con una mejora medida de entre 1,29x y 1,42x en velocidad de decodificacion y una fidelidad de 67,6 dB SNR frente al decodificador PyTorch original.

No es un modelo de lenguaje ni un generador de audio completo: es un componente auxiliar (VAE) de unos 136 millones de parametros cuyo proposito es convertir latentes en audio durante la inferencia de ACE-Step 1.5. El repositorio ocupa 0,4 GB y tiene un uso muy limitado en el Hub (225 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE (autoencoder variacional) para latentes de audio; decodificador DreamVAE + codificador original de ACE-Step 1.5 |
| Parametros totales | 135.971.458 (segun metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica / no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | F32 (unico fichero publicado: `vae-DreamVAE-F32.gguf`) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es DreamVAE, desarrollado por daydreamlive, descrito por el autor como un decodificador mas pequeno y rapido para los latentes de ACE-Step 1.5. La conversion a GGUF mantiene el decodificador en F32 sin alteraciones y conserva el codificador estandar de ACE-Step 1.5 copiado byte a byte, lo que garantiza compatibilidad con cualquier flujo que cargue un VAE (incluidos cover y restyle).

No se dispone de informacion sobre la arquitectura interna detallada del VAE, el dataset de entrenamiento, el numero de tokens o clips de audio utilizados, ni sobre si hubo tecnicas de ajuste fino o alineacion. El autor reporta dos comprobaciones tecnicas: 67,6 dB de SNR frente al decodificador PyTorch upstream sobre los mismos latentes, y una velocidad de decodificacion VAE entre 1,29x y 1,42x superior al decodificador estandar. El autor advierte ademas que esta cifra queda muy por debajo de la publicitada por upstream con TensorRT y que no se ha realizado ninguna prueba de escucha subjetiva.

## Capacidades

- Decodificacion de latentes de audio a forma de onda para el pipeline de ACE-Step 1.5.
- Codificacion de audio a latentes mediante el codificador original de ACE-Step 1.5, habilitando tareas de cover y restyle.
- Funciona como VAE intercambiable (drop-in) en HOT-Step-CPP y en cualquier cargador que espere un VAE.
- No realiza generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling, function calling ni comportamiento de agente.
- No tiene capacidades multilingues (es un componente de audio, no un modelo de lenguaje).
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Decodificacion acelerada en HOT-Step-CPP: sustituir el VAE estandar por `vae-DreamVAE-F32.gguf` para reducir el tiempo de decodificacion entre 1,29x y 1,42x en cada generacion de audio, manteniendo 67,6 dB de SNR respecto al decodificador PyTorch.
- Tareas de cover y restyle: al incluir el codificador original de ACE-Step 1.5 copiado byte a byte, el paquete puede usarse en flujos que requieren codificar audio de entrada y no solo decodificar latentes.
- Despliegue en entornos con recursos limitados: al ser un unico fichero GGUF de 0,4 GB en F32, simplifica la distribucion del VAE junto con el resto de pesos GGUF del pipeline.
- Integracion en pipelines de generacion musical local: cargar el VAE solo cuando el usuario lo selecciona o cuando es el unico VAE instalado, segun el comportamiento descrito por el autor.
- Evaluacion comparativa de decodificadores: usar el fichero como referencia F32 para medir SNR y velocidad frente al decodificador estandar de ACE-Step 1.5 en un mismo conjunto de latentes.
- Reproducibilidad de conversiones: el script `engine/tools/convert-dreamvae.py` del repositorio HOT-Step-CPP permite regenerar el GGUF a partir del `model.safetensors` upstream (sha256 que empieza por `41141656`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no es un modelo de lenguaje. El autor reporta las siguientes metricas especificas:

| Metrica | Valor |
|---|---|
| SNR frente al decodificador PyTorch upstream | 67,6 dB |
| Aceleracion de decodificacion VAE | 1,29x a 1,42x frente al decodificador estandar |
| Prueba de escucha subjetiva | no realizada |
| Comparacion con cifra TensorRT upstream | muy por debajo, segun el autor |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el fichero GGUF ocupa parte de los 0,4 GB del repositorio y los pesos suman 135.971.458 parametros en F32 (aproximadamente 0,5 GB en memoria si se cargan completos en F32).
- GPU recomendadas: no disponible; al ser un VAE de ~136 M de parametros, es previsible que quepa en GPUs consumer, pero el autor no publica requisitos.
- Cabe en GPU consumer: previsiblemente si, por tamano, aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: HOT-Step-CPP (motor para el que se empaqueta); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: unica referencia la aceleracion relativa de 1,29x a 1,42x en decodificacion VAE frente al decodificador estandar; no hay cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ace-Step-1.5-DreamVAE-GGUF (este) | 135.971.458 | no aplica | 67,6 dB SNR; 1,29x-1,42x mas rapido que el decodificador estandar | Apache-2.0 | GGUF en Hugging Face |
| daydreamlive/DreamVAE (upstream) | no disponible | no aplica | Referencia PyTorch; el autor reporta cifra TensorRT superior | Apache-2.0 | Hugging Face |
| Decodificador VAE estandar de ACE-Step 1.5 | no disponible | no aplica | Base de comparacion (1x) | no disponible | incluido en ACE-Step 1.5 |

## Limitaciones y advertencias

- No se ha realizado prueba de escucha subjetiva; la calidad percibida del audio decodificado no esta validada.
- La aceleracion reportada (1,29x-1,42x) queda muy por debajo de la cifra publicitada por upstream con TensorRT, segun el propio autor.
- El paquete es opcional en HOT-Step-CPP: solo se usa si el usuario lo selecciona o si es el unico VAE instalado.
- Solo se publica una cuantizacion (F32); no hay versiones F16, Q8 ni Q4.
- El codificador no es DreamVAE sino el de ACE-Step 1.5 copiado byte a byte; no debe asumirse una mejora en la codificacion.
- No hay informacion sobre sesgos, riesgos de alucinacion (no aplica a un VAE) ni limitaciones de idioma.
- La licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base daydreamlive/DreamVAE.
- El repositorio tiene un uso muy bajo (225 descargas, 0 likes) y fue creado y actualizado el mismo dia (2026-12-18), por lo que no hay historial de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/scragnog/Ace-Step-1.5-DreamVAE-GGUF
- Modelo base DreamVAE: https://huggingface.co/daydreamlive/DreamVAE
- Repositorio HOT-Step-CPP: https://github.com/scragnog/HOT-Step-CPP
- Script de conversion: https://github.com/scragnog/HOT-Step-CPP/blob/master/engine/tools/convert-dreamvae.py
