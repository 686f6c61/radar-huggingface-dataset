# SeoulStreamingStation/KLM-X-Trainer

## Resumen

KLM-X-Trainer es un entorno de entrenamiento e inferencia de conversión de voz a canto (singing voice conversion) distribuido como aplicación de escritorio para Windows y como cuaderno de Google Colab, alojado en el repositorio de Hugging Face SeoulStreamingStation/KLM-X-Trainer. No es un modelo de lenguaje: es una suite que agrupa dos modelos de voz propios, SEREN (conversión de voz cantada preservando pronunciación, melodía y dinámica) y KLM-X (generador de audio a 44,1 kHz), junto con un extractor de tono fundamental denominado AURA II.

La versión documentada, 1.68.1, introduce dos cambios relevantes: la sustitución del generador de KLM-X, que pasa de BigVGAN a LYRA-GAN a 44,1 kHz, y la mejora de AURA II en la detección de tono en los límites entre voz y silencio, con una comprobación adicional en el rango de 65 Hz a 450 Hz que emplea periodicidad y confianza. La versión 1.68 incluye el motor y las funciones de aceleración, pero el autor indica explícitamente que los nuevos pesos preentrenados de KLM-X no se han publicado.

El repositorio, de 117,2 GB, aloja ejecutables, parches, cuadernos, guías en cuatro idiomas y modelos preentrenados como los pares BETA SEREN_32khz_1220 y SEREN_40Khz_1220. La relevancia práctica es que permite entrenar y aplicar modelos de conversión de voz cantada de forma local con GPU NVIDIA, aunque con requisitos de hardware elevados y una discontinuidad de compatibilidad importante respecto a la versión 1.67.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible en detalle; la suite incluye conversión de voz cantada SEREN, generador de audio KLM-X basado en LYRA-GAN (antes BigVGAN) y extractor de tono AURA II |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se describe un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles en la metadata; la documentación y las guías están en inglés, coreano, japonés y chino simplificado. AURA II funciona sin configuración de idioma |
| Licencia | CC-BY-2.0 |
| Formato de pesos | no disponible (los artefactos publicados incluyen ejecutable .exe, parches, cuaderno .ipynb y carpetas de modelos preentrenados) |
| Frecuencia de muestreo del generador | 44,1 kHz (KLM-X con LYRA-GAN); modelos SEREN BETA a 32 kHz y 40 kHz |
| Plataformas | Windows (instalador y parche) y Google Colab |
| Aceleración | CUDA Graphs opcional en GPU NVIDIA única con BF16; batch 2, 4, 8 y 16 para SEREN y 2 y 4 para KLM-X |

## Arquitectura y entrenamiento

La información disponible describe una arquitectura modular. SEREN es el modelo de conversión de voz a canto: transforma una interpretación vocal en una voz objetivo manteniendo la pronunciación, la melodía y las dinámicas. KLM-X actúa como generador de audio y en la versión 1.68 pasa a utilizar LYRA-GAN a 44,1 kHz para la generación, reemplazando la canalización anterior basada en BigVGAN. AURA II es el extractor de tono fundamental: en la versión 1.68.1 añade una comprobación en el rango de 65 Hz a 450 Hz para los contornos de tono adyacentes a tramas sin voz de 10 ms, usando periodicidad y confianza, y funciona independientemente del idioma.

Los modelos preentrenados publicados en el repositorio, SEREN_32khz_1220 (BETA) y SEREN_40Khz_1220 (BETA), proceden del epoch 7, paso 818.636, y se recomiendan con los ajustes LEXA-FX8E y KLM-AURA Direct; el entrenamiento nuevo de SEREN admite VELA II. No se indica el número de tokens ni la composición del dataset, ni si se emplearon técnicas como RLHF o DPO. En la versión 1.68, el autor indica que los nuevos pesos de entrenamiento de KLM-X no se distribuyen, y PARA el reentrenamiento se debe proporcionar un par generador y discriminador LYRA-GAN compatible. La aceleración mediante CUDA Graphs se aplica de forma opcional en ejecuciones BF16 con una única GPU NVIDIA, siempre que el tamaño de batch y la memoria libre tras la caché coincidan con la configuración soportada; en caso contrario se usa la ejecución ordinaria.

## Capacidades

- Conversión de voz cantada: transforma una voz en otra preservando pronunciación, melodía y dinámica.
- Extracción y seguimiento de tono fundamental con AURA II, con filtrado de detecciones espurias en los límites entre voz y silencio.
- Generación de audio a 44,1 kHz mediante el generador de KLM-X.
- Entrenamiento personalizado (fine-tuning) de SEREN y KLM-X desde la propia aplicación o desde Colab.
- Soporte de modelos preentrenados seleccionables, incluidas variantes BETA a 32 kHz y 40 kHz.
- Combinación de componentes: LEXA-FX8E y KLM-AURA Direct; VELA II para nuevos entrenamientos de SEREN.
- Monitorización del entrenamiento en el cuaderno de Colab.
- Notificaciones y descargas opcionales de modelos preentrenados desde la aplicación.
- Interfaz de edición y gestión de proyectos con guardado y copia de seguridad.
- Actualización dentro de la aplicación o mediante parche único correspondiente a la versión instalada.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Sustitución de voz en producción musical: aplicar SEREN a una pista vocal ya grabada para obtener una voz diferente manteniendo la letra, la afinación y la dinámica original. Es adecuado porque el modelo está diseñado específicamente para preservar esos tres atributos en la conversión.
- Creación de bancos de voces para proyectos propios: entrenar un modelo con la voz de un cantante (con su consentimiento) para generar interpretaciones en nuevas canciones, usando el modo de fine-tuning de la aplicación o de Colab.
- Maquetas y demos previas a la grabación: convertir voces guía en la voz final deseada para evaluar arreglos y melodías antes de contratar un cantante o entrar en estudio.
- Edición de afinación asistida: combinar el extractor AURA II con el generador para corregir notas y suavizar transiciones de tono sin alterar el timbre general de la voz.
- Experimentación acústica y de re-síntesis: usar la salida a 44,1 kHz de KLM-X para aplicar el modelo a fragmentos con requisitos de calidad altos.
- Investigación sobre conversión de voz cantada: el repositorio publica un informe de 29 páginas que compara SEREN con RVC-V2, estudia el seguimiento de notas agudas y documenta las limitaciones de las conversiones, lo que facilita la reproducibilidad y la comparación metodológica.
- Prototipado en la nube sin GPU local: el cuaderno de Colab permite realizar inferencia y entrenamiento básicos, verificando el motor y reutilizando la caché de modelos en Drive tras comprobar su integridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Existe un informe de arquitectura y notas de investigación de 29 páginas que compara SEREN con RVC-V2 y analiza el seguimiento de notas agudas, pero no se incluyen cifras numéricas en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño total del repositorio es de 117,2 GB, e incluye múltiples artefactos y modelos, no los pesos de un único modelo.
- GPU recomendadas: no disponible; la documentación menciona explícitamente ejecución opcional con CUDA Graphs en una única GPU NVIDIA con BF16.
- GPU de consumo: no se confirma compatibilidad con tarjetas concretas. La aceleración opcional mediante CUDA Graphs sugiere soporte de GPU NVIDIA con capacidad de cómputo para BF16 y CUDA Graphs.
- Configuraciones de batch soportadas con CUDA Graphs: 2, 4, 8 y 16 para SEREN; 2 y 4 para KLM-X.
- Despliegue: instalador de Windows (.exe) y parches, aplicación de escritorio y cuaderno de Google Colab. No se mencionan vLLM, llama.cpp, Ollama ni TGI, incompatibles con la naturaleza de modelo de generación de voz.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Función | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KLM-X-Trainer (SEREN + KLM-X) | Conversión de voz cantada y entrenamiento | no disponible | no disponible | CC-BY-2.0 | Repositorio HF con ejecutable, cuaderno y modelos preentrenados |
| RVC-V2 | Conversión de voz (referencia citada en el informe de SEREN) | no disponible | no disponible | no disponible | no disponible |
| VELA II | Componente mencionado para entrenamiento de SEREN | no disponible | no disponible | no disponible | Incluido en la suite |
| LEXA-FX8E y KLM-AURA Direct | Componentes de configuración recomendada | no disponible | no disponible | no disponible | Incluidos en la suite |

La única comparación documentada por el autor es frente a RVC-V2 en un informe de arquitectura y notas de investigación; los detalles numéricos de esa comparación no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Ruptura de compatibilidad: los proyectos de KLM-X creados con BigVGAN no pueden reanudarse ni ejecutar inferencia en la versión 1.68 o posterior. Es obligatorio respaldar la instalación y los proyectos de la versión 1.67 antes de actualizar.
- En la versión 1.68 no se incluyen nuevos pesos preentrenados de KLM-X; para entrenar hay que aportar un par compatible de generador y discriminador LYRA-GAN.
- La distribución pública de E30 se ha retirado.
- La mejora de AURA II en 1.68.1 puede acortar ligeramente finales de voz muy débiles; el cambio solo afecta a la nueva extracción e inferencia, no a los archivos F0 ya guardados.
- Los modelos SEREN_32khz_1220 y SEREN_40Khz_1220 están marcados como BETA.
- No se documentan sesgos, tasa de alucinación ni limitaciones por idioma más allá de la comparación con RVC-V2 referida en el informe.
- Licencia CC-BY-2.0: permite uso comercial con atribución obligatoria; conviene revisar las condiciones exactas antes de distribuir audio sintetizado en producciones comerciales.
- Riesgo legal y ético en producción: la conversión de voz plantea problemas de consentimiento, derechos de imagen vocal y falsificaciones; el material no incluye salvaguardas documentadas.
- Guardado y cierre de la aplicación: el autor recomienda guardar el trabajo y cerrar la aplicación antes de actualizar, y usar solo el actualizador interno o un único parche acorde a la versión instalada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SeoulStreamingStation/KLM-X-Trainer
- Instalador de Windows 1.68.1: https://huggingface.co/SeoulStreamingStation/KLM-X-Trainer/resolve/main/releases/v1.68.1/KLM_Trainer_v_1_68_1.exe?download=true
- Parche 1.68.1 en GitHub: https://github.com/vmsystem/KLM-Trainer-Releases/releases/tag/v1.68.1
- Cuaderno de Colab: https://huggingface.co/SeoulStreamingStation/KLM-X-Trainer/resolve/main/Colab/KLM_Trainer_Colab.ipynb?download=true
- Tutorial 1.63.5 (PDF, 133 páginas, en inglés, coreano, japonés y chino simplificado): https://huggingface.co/SeoulStreamingStation/KLM-X-Trainer/resolve/main/Guides/KLM_Trainer_1.63.5_Tutorial.pdf?download=true
- Guía rápida en inglés: https://huggingface.co/SeoulStreamingStation/KLM-X-Trainer/resolve/main/Guides/KLM_Trainer_Guide_EN.txt?download=true
- Guía rápida en coreano: https://huggingface.co/SeoulStreamingStation/KLM-X-Trainer/resolve/main/Guides/KLM_Trainer_Guide_KO.txt?download=true
- Informe de arquitectura y notas de investigación de SEREN (inglés): https://huggingface.co/SeoulStreamingStation/KLM-X-Trainer/resolve/main/Guides/SEREN/SEREN_Architecture_1.6_EN.pdf
- Informe de SEREN (coreano): https://huggingface.co/SeoulStreamingStation/KLM-X-Trainer/resolve/main/Guides/SEREN/SEREN_Architecture_1.6_KO.pdf
- Informe de SEREN (japonés): https://huggingface.co/SeoulStreamingStation/KLM-X-Trainer/resolve/main/Guides/SEREN/SEREN_Architecture_1.6_JA.pdf
- Modelos preentrenados SEREN_32khz_1220 (BETA): https://huggingface.co/SeoulStreamingStation/KLM-X-Trainer/tree/main/Pretrained_Models/SEREN_32khz_1220%20%28BETA%29
- Modelos preentrenados SEREN_40Khz_1220 (BETA): https://huggingface.co/SeoulStreamingStation/KLM-X-Trainer/tree/main/Pretrained_Models/SEREN_40Khz_1220%20%28BETA%29
