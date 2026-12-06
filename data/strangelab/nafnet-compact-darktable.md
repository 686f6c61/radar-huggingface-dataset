# strangelab/NAFNet-Compact-Darktable

## Resumen

NAFNet-Compact-Darktable es un paquete de pesos optimizado del modelo NAFNet (Nonlinear Activation Free Network) destinado al módulo Neural Restore de darktable, el editor de fotografía RAW de código abierto. Lo publica el usuario strangelab y no entrena un modelo nuevo: reempaqueta los pesos oficiales de NAFNet-SIDD-width32 de Megvii Research, incluidos en el catálogo de modelos de darktable 5.6.0, almacenando los tensores grandes en FP16 y expandiéndolos a FP32 durante la inferencia. El resultado es un fichero `.dtmodel` de 54,0 MB frente a los 108,4 MB del paquete oficial.

El modelo resuelve la reducción de ruido RGB tras el demosaicing en flujos de revelado RAW. Su relevancia es práctica: permite ejecutar un denoiser NAFNet en darktable 5.6.2 con la mitad de descarga y sin cambios medibles en la salida, lo que facilita su uso en equipos con poco espacio o en instalaciones donde el tamaño del paquete importa. Es un modelo de imagen a imagen, no un LLM: no procesa texto ni tiene ventana de contexto en el sentido habitual.

La arquitectura subyacente es NAFNet, una red convolucional sin funciones de activación no lineales (sustituidas por SimpleGate y simplificada channel attention), con ancho 32 en la variante SIDD. El paquete está pensado exclusivamente para darktable y se distribuye con licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | NAFNet (Nonlinear Activation Free Network), variante SIDD-width32 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen a imagen) |
| Tipos de cuantización | pesos grandes en FP16, expandidos a FP32 en inferencia |
| Idiomas soportados | no aplica (procesamiento de imagen) |
| Licencia | MIT |
| Formato de pesos | `.dtmodel` (paquete darktable con ONNX Runtime), tensores FP16 |

## Arquitectura y entrenamiento

NAFNet es una red convolucional para restauración de imagen que elimina las funciones de activación no lineales tradicionales (ReLU, GELU) en favor de bloques SimpleGate y una atención de canal simplificada, lo que reduce coste computacional manteniendo calidad. La variante empaquetada aquí es NAFNet-SIDD-width32, entrenada originalmente por Megvii Research sobre el dataset SIDD de ruido en sensores de cámara. Este paquete no reentrena ni ajusta los pesos: parte del paquete oficial de darktable 5.6.0, preserva los atributos de preprocesado upstream y la licencia y avisos originales, y solo cambia el almacenamiento de los tensores grandes a FP16.

La innovación del paquete es de empaquetado y despliegue: la expansión a FP32 en tiempo de inferencia mantiene la precisión numérica mientras reduce a la mitad el tamaño de descarga. Las mediciones del autor, realizadas con el importador de darktable 5.6.2 y el denoiser RGB por tiles con ONNX Runtime sobre CPU Apple Silicon, muestran una diferencia máxima frente al paquete oficial de 0,053 niveles de 8 bits antes del redondeo en 15 pares de ruido de cámara PolyU y tres controles limpios, y de 0,049 niveles en un recorte de 1.152 × 1.152 procesado en cuatro tiles.

## Capacidades

- Reducción de ruido RGB en imágenes tras el demosaicing, integrada en el módulo Neural Restore de darktable.
- Procesamiento por tiles, lo que permite aplicar el denoiser a imágenes de gran tamaño con memoria acotada.
- Ejecución mediante ONNX Runtime dentro de darktable, sin dependencias externas adicionales.
- Compatibilidad con el importador de modelos `.dtmodel` de darktable 5.6.2 (Preferencias → AI → Importar desde archivo).
- Equivalencia numérica prácticamente exacta con el paquete NAFNet oficial de darktable.
- No soporta tool calling, agentes, texto, visión semántica ni capacidades multilingües: es un modelo puramente de imagen a imagen.

## Casos de uso

- Revelado RAW en darktable: aplicar el denoiser tras el demosaicing en el flujo Neural Restore → denoise para reducir ruido de cámara en fotos de alta ISO, usando el paquete compacto para ahorrar espacio en disco.
- Instalaciones con almacenamiento limitado: sustituir el paquete oficial de 108,4 MB por este de 54,0 MB en equipos con poco espacio o en despliegues masivos de darktable en aulas y laboratorios.
- Procesamiento por lotes de imágenes: integrar el modelo en scripts que invoquen darktable-cli con el módulo Neural Restore para limpiar series de fotos con el mismo perfil de ruido.
- Flujos de fotografía nocturna y conciertos: reducir ruido en tomas a ISO alto donde el ruido de cámara domina, antes de aplicar ajustes de color y nitidez.
- Comparación de denoisers: usar el paquete como referencia NAFNet compacta frente a NIND (37,07 dB PSNR medio en el panel del autor) u OpenCV non-local means (38,05 dB) en pruebas propias.
- Docencia y demostración: mostrar el funcionamiento de un denoiser neuronal en darktable con una descarga reducida y un proceso de instalación de cuatro pasos.
- Archivado y distribución: incluir el fichero `.dtmodel` en paquetes de configuración de darktable para equipos de trabajo, al ser más ligero que el oficial.

## Benchmarks y rendimiento

| Modelo | PSNR medio (15 recortes PolyU) | Tiempo por recorte 512 × 512 | Tiempo imagen 4 tiles (1.152 × 1.152) |
|---|---|---|---|
| NAFNet oficial (stock) | 38,09 dB | ~1,42 s | ~6 s |
| NAFNet compact (este paquete) | no reportado por separado; diferencia máxima 0,053 niveles de 8 bits frente al stock | ~1,42 s | ~6 s |
| NIND por defecto | 37,07 dB | no disponible | no disponible |
| OpenCV non-local means | 38,05 dB | no disponible | no disponible |

Mediciones del autor sobre CPU Apple Silicon con ONNX Runtime. El panel cubre ruido de cámara tras demosaicing y no sustituye una evaluación sobre archivos propios.

## Requisitos de hardware

- VRAM: no aplica de forma directa; el modelo corre en CPU mediante ONNX Runtime dentro de darktable. En GPU, el consumo es reducido por el tamaño del paquete (54 MB) y el procesamiento por tiles.
- GPU recomendadas: no se especifican; el autor midió sobre CPU Apple Silicon. Cualquier GPU compatible con ONNX Runtime que darktable detecte puede acelerar la inferencia.
- GPU de consumo: el modelo cabe holgadamente en cualquier GPU de consumo moderna por tamaño de pesos; la limitación real es la memoria para los tiles de imagen.
- Despliegue: exclusivamente a través de darktable 5.6.2 (Preferencias → AI → Importar desde archivo) con ONNX Runtime. No está pensado para vLLM, llama.cpp, Ollama ni TGI, que son entornos de LLM.
- Latencia y throughput: ~1,42 s por recorte de 512 × 512 y ~6 s para una imagen de 1.152 × 1.152 en cuatro tiles, medidos en CPU Apple Silicon.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño de paquete | PSNR (panel autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NAFNet-Compact-Darktable | NAFNet SIDD-width32, FP16 | 54,0 MB | equivalente al stock (dif. máx. 0,053 niveles) | MIT | Hugging Face |
| NAFNet oficial darktable 5.6.0 | NAFNet SIDD-width32 | 108,4 MB | 38,09 dB | ver licencia upstream | catálogo darktable-ai |
| NIND por defecto | denoiser neuronal darktable | 55,0 MB | 37,07 dB | ver licencia upstream | catálogo darktable |
| OpenCV non-local means | denoiser clásico | no aplica | 38,05 dB | Apache 2.0 (OpenCV) | OpenCV |

## Limitaciones y advertencias

- Modelo específico de darktable: el fichero `.dtmodel` solo se importa en darktable 5.6.2 o versiones compatibles; no es un ONNX genérico listo para otros frameworks sin conversión.
- Ámbito de ruido limitado: el panel del autor cubre ruido de cámara tras demosaicing; para datos de sensor en RAW debe usarse la tarea raw denoise de darktable, no este modelo.
- Evaluación reducida: las métricas provienen de 15 recortes PolyU y tres controles en un único Mac; no hay garantía de comportamiento equivalente en otros sensores, ISOs o flujos de edición.
- Sin datos de sesgo ni alucinación en el sentido de LLM, pero sí riesgo de artefactos: suavizado excesivo, pérdida de detalle fino o halos en imágenes con texturas repetitivas.
- Licencia MIT para el paquete, con la licencia y avisos originales de NAFNet preservados; conviene revisar los términos upstream antes de redistribuir modificaciones.
- Sin soporte de texto, idiomas ni contexto: no debe evaluarse como modelo de lenguaje.
- El autor no publica parámetros totales ni detalles de entrenamiento propios; cualquier dato de entrenamiento corresponde a Megvii Research, no a este reempaquetado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/NAFNet-Compact-Darktable
- Descarga directa del paquete: https://huggingface.co/strangelab/NAFNet-Compact-Darktable/resolve/main/denoise-nafnet-compact.dtmodel
- Documentación de importación de darktable: https://docs.darktable.org/usermanual/5.6/en/preferences-settings/ai/
- Release oficial de modelos darktable 5.6.0: https://github.com/darktable-org/darktable-ai/releases/tag/release-5.6.0
- Código y entrenamiento de NAFNet (Megvii Research): https://github.com/megvii-research/NAFNet/tree/2b4af71ebe098a92a75910c233a3965a3e93ede4
