# ph99/bandit-v2-fp16

## Resumen

BandIt v2 FP16 for MarginGloss es una conversión no oficial del modelo BandIt v2, un sistema de separación de fuentes de audio cinematográfico desarrollado originalmente por Karn Watcharasupat, Chih-Wei Wu e Iroro Orife en el contexto del dataset Divide and Remaster (DnR). Esta versión concreta, publicada por el usuario ph99, adapta los pesos originales para su uso en el motor de separación de audio WebGPU de MarginGloss, empleando un formato binario propietario denominado BQT2 y cuantización en FP16.

El modelo retiene únicamente dos cabeceras de salida (voz y música) del checkpoint original `checkpoint-multi.ckpt`, descartando el resto de fuentes posibles. Opera a una frecuencia de muestreo de 48 kHz y está pensado para ejecutarse en el navegador mediante WebGPU, lo que permite separar pistas de audio sin necesidad de infraestructura de servidor.

Su relevancia es limitada y muy específica: no es un modelo de propósito general ni un checkpoint estándar de PyTorch, sino un artefacto de despliegue orientado a un runtime concreto. El repositorio ocupa aproximadamente 0,1 GB y el archivo principal `bandit-v2-fp16.bin` pesa 57.244.688 bytes. La licencia es CC BY-SA 4.0, lo que impone obligaciones de atribución y compartición bajo la misma licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BandIt v2 (separación de fuentes de audio; arquitectura interna no detallada en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio) |
| Tipos de cuantizacion | FP16 |
| Idiomas soportados | no disponible (el dataset original DnR tiene soporte multilingüe según el paper, pero no se detalla en esta ficha) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | Binario propietario BQT2 (`bandit-v2-fp16.bin`), no es un checkpoint estándar de PyTorch |

## Arquitectura y entrenamiento

El modelo original BandIt v2 se enmarca en el trabajo "Remastering Divide and Remaster: A Cinematic Audio Source Separation Dataset with Multilingual Support", que introduce el dataset DnR para separación de fuentes de audio cinematográfico con soporte multilingüe. La información disponible no detalla la arquitectura interna concreta (tipo de red, número de capas, mecanismos de atención o convolucionales), por lo que no es posible describirla con rigor.

Esta conversión concreta retiene las cabeceras de voz y música del checkpoint original `checkpoint-multi.ckpt`, convierte los pesos a FP16 y los empaqueta en el formato BQT2 para el runtime WebGPU de MarginGloss. No se ha realizado un reentrenamiento ni un ajuste fino: se trata de una adaptación de formato y precisión. No se dispone de datos sobre el número de tokens o horas de audio empleados en el entrenamiento original, ni sobre si hubo etapas de RLHF o DPO (no aplicables en un modelo de separación de audio).

## Capacidades

- Separación de fuentes de audio en dos pistas: voz (speech) y música (music).
- Procesamiento a 48 kHz de frecuencia de muestreo.
- Ejecución en navegador mediante WebGPU a través del motor de MarginGloss.
- Formato binario optimizado (BQT2) para carga eficiente en el runtime WebGPU.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No dispone de tool calling, function calling ni capacidades de agentes.
- No se documentan capacidades multilingües específicas en esta conversión, aunque el dataset original DnR las contempla.

## Casos de uso

- Separación de voz y música en el navegador: el modelo permite aislar la pista vocal de una mezcla musical directamente en el cliente mediante WebGPU, sin enviar el audio a un servidor, lo que es adecuado para aplicaciones de edición de audio en línea con requisitos de privacidad.
- Karaoke o eliminación de voz en tiempo real: al retener la cabecera de música, puede emplearse para generar pistas instrumentales a partir de canciones, con procesamiento local en el navegador.
- Herramientas de producción musical en web: integración en editores de audio basados en navegador para separar stems de voz y música antes de aplicar efectos o mezclas.
- Extracción de voz para transcripción: aislar la voz de una mezcla con música de fondo antes de pasarla a un sistema de reconocimiento automático de habla, mejorando la relación señal-ruido.
- Procesamiento de audio en aplicaciones de bajo recurso: al ejecutarse en WebGPU del cliente, evita costes de infraestructura de servidor y es adecuado para aplicaciones con presupuesto limitado.
- Prototipado de pipelines de separación de fuentes: sirve como componente de prueba en entornos de investigación que necesiten separar voz y música rápidamente sin montar un stack de inferencia completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el archivo de pesos ocupa 57.244.688 bytes (aproximadamente 54,6 MiB) en FP16, por lo que el modelo es muy ligero y cabe holgadamente en cualquier GPU con unos pocos cientos de MB de memoria disponible.
- GPU recomendadas: cualquier GPU compatible con WebGPU (navegadores Chromium, Firefox con soporte WebGPU); no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, dado el tamaño reducido de los pesos; se espera que funcione en GPUs integradas y dedicadas de gama baja con soporte WebGPU.
- Opciones de despliegue: runtime WebGPU de MarginGloss (formato BQT2). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BandIt v2 FP16 (esta ficha) | Separación de audio (voz/música) | no disponible | no aplica | CC BY-SA 4.0 | Hugging Face (conversión no oficial) |
| BandIt v2 original (`checkpoint-multi.ckpt`) | Separación de audio multi-fuente | no disponible | no aplica | CC BY-SA 4.0 | Zenodo (DOI 10.5281/zenodo.12701995) |
| Demucs (referencia de la categoría) | Separación de audio | no disponible en esta ficha | no aplica | no disponible en esta ficha | no disponible en esta ficha |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Conversión no oficial: no está respaldada por los autores originales y no implica su aprobación.
- Solo dos cabeceras: se han descartado las demás fuentes del checkpoint original, por lo que no separa efectos, diálogo ni otras categorías presentes en el modelo completo.
- Formato propietario BQT2: no es un checkpoint estándar de PyTorch, lo que impide su carga directa en frameworks convencionales sin conversión previa.
- Licencia CC BY-SA 4.0: impone atribución obligatoria y compartición bajo la misma licencia; cualquier uso derivado debe respetar estas condiciones, lo que puede ser restrictivo para productos comerciales cerrados.
- Sin datos de evaluación: no hay benchmarks publicados en la información disponible, por lo que el rendimiento real en separación de fuentes no está verificado en esta ficha.
- Dependencia de WebGPU: el despliegue está atado a un runtime concreto (MarginGloss) y a la disponibilidad de WebGPU en el navegador, lo que limita la portabilidad.
- Riesgo de artefactos de separación: como todo modelo de separación de fuentes, puede introducir artefactos o sangrado entre pistas, especialmente en mezclas complejas; no se documentan métricas al respecto.
- Sin información sobre sesgos ni idiomas: no se detallan sesgos conocidos ni el comportamiento multilingüe específico de esta conversión.

## Enlaces

- Hugging Face: https://huggingface.co/ph99/bandit-v2-fp16
- MarginGloss: https://margingloss.com/
- Paper y pesos originales (Zenodo): https://doi.org/10.5281/zenodo.12701995
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
